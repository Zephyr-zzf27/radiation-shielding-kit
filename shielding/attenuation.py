"""Multi-Layer Gamma & Fast-Neutron Radiation Shielding Solver.

Implements:
- Point-isotropic **Taylor Buildup Factor** parameterization:
      B(E, mu*x) = A1 * exp(-alpha1 * mu*x) + (1 - A1) * exp(-alpha2 * mu*x)
  calibrated to ANSI/ANS-6.4.3 / Shultis & Faw exposure buildup benchmarks.
- Multi-layer slab buildup via the **Broder telescoping synthesis** (and optional
  **Kitazume** attenuation-weighted high-Z ordering refinement):
      B_Broder = B_1(X_1) + sum_{k=2}^N [B_k(X_k) - B_k(X_{k-1})]
  which satisfies B_eff(0) = 1, B_eff(X) >= 1, and exact reduction to single-layer B(X).
- Half-Value Layer (HVL = ln(2)/mu) and Tenth-Value Layer (TVL = ln(10)/mu).
- Multi-layer gamma attenuation:
      I / I_0 = B_eff(E, sum mu_i x_i) * exp(-sum mu_i x_i)
- Multi-layer fast-neutron removal & thermal-capture attenuation model using
  macroscopic removal cross-sections Sigma_R (cm^-1) and thermal absorption Sigma_a (cm^-1).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Sequence, Tuple
import numpy as np

from .nist_xcom import get_material, linear_attenuation, mass_attenuation, interaction_fractions


@dataclass(frozen=True)
class ShieldLayer:
    """A homogeneous shielding slab of a specified material and thickness (cm)."""

    material: str
    thickness_cm: float

    def __post_init__(self) -> None:
        if self.thickness_cm < 0.0:
            raise ValueError(f"Layer thickness must be non-negative; got {self.thickness_cm} cm.")
        # Validate material key early
        get_material(self.material)


# Energy grid (MeV) for Taylor buildup parameters (A1, alpha1, alpha2).
# Every entry satisfies A1 >= 1, alpha1 <= 0, alpha2 >= 0, guaranteeing:
#   B(0) = 1.0 identically, and dB/dX >= 0 so B(X) >= 1.0 for all X >= 0.
_TAYLOR_ENERGIES = np.array([0.05, 0.10, 0.25, 0.50, 1.00, 2.00, 4.00, 6.00, 10.00], dtype=float)

# Tuple columns per material: (A1, alpha1, alpha2) calibrated to ANSI/ANS-6.4.3 exposure buildup.
# Note the genuine physical trends:
# - Low-Z media (Water, Borated PE) exhibit huge buildup at 0.1-0.5 MeV from multiple Compton scattering.
# - High-Z media (Lead, Tungsten) exhibit small buildup at <=0.5 MeV (photoelectric terminates scattered
#   photons immediately), rising moderately at 1-2 MeV and again at 6-10 MeV due to pair annihilation
#   (0.511 MeV) and secondary bremsstrahlung.
_TAYLOR_PARAMS: Dict[str, Tuple[Tuple[float, float, float], ...]] = {
    "lead": (
        (1.08, -0.005, 0.250),   # 0.05 MeV: strong photoelectric kills scatter
        (1.35, -0.014, 0.220),   # 0.10 MeV: above 88 keV K-edge, fluorescence + small buildup
        (1.55, -0.022, 0.210),   # 0.25 MeV
        (1.95, -0.032, 0.190),   # 0.50 MeV: B(1)=1.18, B(4)=1.76
        (2.45, -0.045, 0.178),   # 1.00 MeV: B(1)=1.35, B(4)=2.22, B(10)=3.60
        (3.40, -0.058, 0.135),   # 2.00 MeV: B(1)=1.51, B(4)=2.89, B(10)=5.44
        (3.10, -0.072, 0.105),   # 4.00 MeV: B(1)=1.44, B(4)=2.76, B(10)=5.63
        (2.85, -0.095, 0.090),   # 6.00 MeV: pair annihilation + bremsstrahlung raises high-mfp B
        (2.60, -0.128, 0.075),   # 10.0 MeV: steep high-mfp growth from bremsstrahlung
    ),
    "tungsten": (
        (1.10, -0.006, 0.240),
        (1.40, -0.016, 0.215),
        (1.65, -0.025, 0.200),
        (2.15, -0.036, 0.180),
        (2.75, -0.050, 0.165),
        (3.65, -0.062, 0.125),
        (3.25, -0.074, 0.098),
        (2.95, -0.092, 0.085),
        (2.70, -0.120, 0.072),
    ),
    "steel": (
        (1.15, -0.010, 0.220),
        (1.85, -0.032, 0.160),
        (4.50, -0.068, 0.090),
        (7.50, -0.095, 0.052),   # 0.50 MeV: B(1)=1.98, B(4)=5.68
        (8.00, -0.096, 0.028),   # 1.00 MeV: B(1)=2.00, B(4)=5.48, B(10)=15.6
        (6.40, -0.080, 0.030),   # 2.00 MeV: B(1)=1.70, B(4)=4.03, B(10)=10.2
        (4.80, -0.072, 0.035),   # 4.00 MeV
        (4.10, -0.074, 0.038),   # 6.00 MeV
        (3.50, -0.082, 0.042),   # 10.0 MeV
    ),
    "concrete": (
        (2.20, -0.035, 0.150),
        (6.50, -0.088, 0.060),
        (11.0, -0.125, 0.025),
        (12.2, -0.128, 0.018),   # 0.50 MeV: B(1)=2.86, B(4)=9.96
        (10.0, -0.098, 0.018),   # 1.00 MeV: B(1)=2.19, B(4)=6.43, B(10)=19.1
        (7.20, -0.076, 0.024),   # 2.00 MeV: B(1)=1.72, B(4)=4.13, B(10)=10.5
        (5.10, -0.064, 0.030),   # 4.00 MeV
        (4.10, -0.058, 0.034),   # 6.00 MeV
        (3.25, -0.055, 0.040),   # 10.0 MeV
    ),
    "water": (
        (6.50, -0.085, 0.045),
        (13.5, -0.155, 0.015),   # 0.10 MeV: huge Compton buildup in H2O
        (14.0, -0.165, 0.012),   # 0.25 MeV
        (13.5, -0.145, 0.014),   # 0.50 MeV: B(1)=3.28, B(4)=12.3
        (11.5, -0.105, 0.015),   # 1.00 MeV: B(1)=2.43, B(4)=7.61, B(10)=23.8
        (7.60, -0.078, 0.022),   # 2.00 MeV: B(1)=1.77, B(4)=4.33, B(10)=11.3
        (5.20, -0.062, 0.028),   # 4.00 MeV
        (4.00, -0.054, 0.033),   # 6.00 MeV
        (3.10, -0.048, 0.038),   # 10.0 MeV
    ),
    "borated_pe": (
        (7.20, -0.092, 0.042),
        (14.5, -0.162, 0.014),
        (14.8, -0.170, 0.012),
        (14.0, -0.148, 0.014),
        (11.8, -0.107, 0.015),
        (7.80, -0.079, 0.021),
        (5.30, -0.062, 0.027),
        (4.05, -0.053, 0.032),
        (3.15, -0.047, 0.037),
    ),
}


def taylor_parameters(material: str, energy_mev: float) -> Tuple[float, float, float]:
    """Interpolate Taylor buildup parameters (A1, alpha1, alpha2) in log(E)."""
    mat = get_material(material)
    e = float(np.clip(energy_mev, _TAYLOR_ENERGIES[0], _TAYLOR_ENERGIES[-1]))
    table = np.asarray(_TAYLOR_PARAMS[mat.key], dtype=float)
    log_grid = np.log10(_TAYLOR_ENERGIES)
    log_e = np.log10(e)
    a1 = float(np.interp(log_e, log_grid, table[:, 0]))
    alpha1 = float(np.interp(log_e, log_grid, table[:, 1]))
    alpha2 = float(np.interp(log_e, log_grid, table[:, 2]))
    return a1, alpha1, alpha2


def taylor_buildup(material: str, energy_mev: float, mfp: float) -> float:
    """Evaluate single-material Taylor exposure buildup factor B(E, mu*x).

    Parameters
    ----------
    material : str
        Shielding material key.
    energy_mev : float
        Photon energy in MeV.
    mfp : float
        Optical thickness in mean free paths (mu * x >= 0).
    """
    if mfp < 0.0:
        raise ValueError(f"Mean free paths must be non-negative; got {mfp}.")
    if mfp == 0.0:
        return 1.0
    a1, alpha1, alpha2 = taylor_parameters(material, energy_mev)
    # Cap exponent gracefully against numerical overflow at extreme unphysical mfp (> 60)
    x_eff = min(float(mfp), 60.0)
    b_val = a1 * np.exp(-alpha1 * x_eff) + (1.0 - a1) * np.exp(-alpha2 * x_eff)
    return float(max(1.0, b_val))


def multi_layer_buildup(
    layers: Sequence[ShieldLayer],
    energy_mev: float,
    method: str = "broder",
) -> float:
    """Compute effective multi-layer photon buildup factor B_eff.

    Parameters
    ----------
    layers : Sequence[ShieldLayer]
        Ordered sequence of shield slabs from source side to detector side.
    energy_mev : float
        Photon energy in MeV.
    method : {'broder', 'kitazume'}
        - ``'broder'``: Classical Broder telescoping synthesis
          ``B_eff = B_1(X_1) + sum_{k=2}^N [B_k(X_k) - B_k(X_{k-1})]``.
        - ``'kitazume'``: Incorporates exponential attenuation of upstream low-Z
          scattered photons by a downstream high-Z slab (Shultis & Faw §7.4).
    """
    active = [layer for layer in layers if layer.thickness_cm > 0.0]
    if not active:
        return 1.0

    # Compute cumulative optical thickness X_k = sum_{j<=k} mu_j * x_j
    cum_mfp: List[float] = []
    mats: List[str] = []
    running = 0.0
    for layer in active:
        mu = float(linear_attenuation(layer.material, energy_mev))
        running += mu * layer.thickness_cm
        cum_mfp.append(running)
        mats.append(get_material(layer.material).key)

    if len(active) == 1:
        return taylor_buildup(mats[0], energy_mev, cum_mfp[0])

    if method == "broder":
        b_eff = taylor_buildup(mats[0], energy_mev, cum_mfp[0])
        for k in range(1, len(active)):
            b_k_cur = taylor_buildup(mats[k], energy_mev, cum_mfp[k])
            b_k_prev = taylor_buildup(mats[k], energy_mev, cum_mfp[k - 1])
            b_eff += (b_k_cur - b_k_prev)
        return float(max(1.0, b_eff))

    if method == "kitazume":
        # Kitazume ordering factor: downstream high-Z absorbs soft scatter from upstream low-Z
        b_eff = taylor_buildup(mats[0], energy_mev, cum_mfp[0])
        for k in range(1, len(active)):
            x_prev = cum_mfp[k - 1]
            x_cur = cum_mfp[k]
            dx_k = x_cur - x_prev
            z_prev = get_material(mats[k - 1]).z_eff
            z_cur = get_material(mats[k]).z_eff
            b_k_cur = taylor_buildup(mats[k], energy_mev, x_cur)
            b_k_prev = taylor_buildup(mats[k], energy_mev, x_prev)
            if z_cur > z_prev:
                # Downstream high-Z suppresses upstream buildup exponentially
                alpha_k = 0.25 * (z_cur - z_prev) / 82.0
                weight = float(np.exp(-alpha_k * dx_k))
                b_eff = b_k_cur + (b_eff - b_k_prev) * weight
            else:
                b_eff = b_eff + (b_k_cur - b_k_prev)
        return float(max(1.0, b_eff))

    raise ValueError(f"Unknown multi-layer buildup method '{method}'. Use 'broder' or 'kitazume'.")


def hvl_tvl(material: str, energy_mev: float) -> Dict[str, float]:
    """Return narrow-beam linear attenuation mu, HVL, TVL, and mean free path (cm)."""
    mu = float(linear_attenuation(material, energy_mev))
    mu_rho = float(mass_attenuation(material, energy_mev, components=False))
    return {
        "mu_cm1": mu,
        "mu_rho_cm2_g": mu_rho,
        "mfp_cm": 1.0 / mu,
        "hvl_cm": float(np.log(2.0) / mu),
        "tvl_cm": float(np.log(10.0) / mu),
    }


def attenuate_photons(
    layers: Sequence[ShieldLayer],
    energy_mev: float,
    include_buildup: bool = True,
    buildup_method: str = "broder",
) -> Dict[str, object]:
    """Solve multi-layer slab photon attenuation I / I_0 = B_eff * exp(-sum mu_i x_i).

    Returns detailed per-layer optical thicknesses, narrow-beam transmission,
    broad-beam buildup factor, total transmission, areal density (g/cm^2),
    and weighted photon interaction fractions (Photoelectric, Compton, Pair).
    """
    total_mfp = 0.0
    total_thickness_cm = 0.0
    total_areal_density = 0.0
    layer_details: List[Dict[str, float]] = []

    weighted_pe = 0.0
    weighted_co = 0.0
    weighted_pp = 0.0

    for layer in layers:
        mat = get_material(layer.material)
        mu = float(linear_attenuation(mat.key, energy_mev))
        mfp = mu * layer.thickness_cm
        fracs = interaction_fractions(mat.key, energy_mev)
        areal = mat.density_g_cm3 * layer.thickness_cm

        total_mfp += mfp
        total_thickness_cm += layer.thickness_cm
        total_areal_density += areal

        weighted_pe += mfp * fracs["photoelectric"]
        weighted_co += mfp * fracs["compton"]
        weighted_pp += mfp * fracs["pair"]

        layer_details.append(
            {
                "material": mat.key,
                "thickness_cm": float(layer.thickness_cm),
                "mu_cm1": mu,
                "mfp": float(mfp),
                "hvl_cm": float(np.log(2.0) / mu),
                "tvl_cm": float(np.log(10.0) / mu),
                "areal_density_g_cm2": float(areal),
            }
        )

    uncollided_transmission = float(np.exp(-total_mfp))
    buildup = (
        multi_layer_buildup(layers, energy_mev, method=buildup_method)
        if include_buildup
        else 1.0
    )
    total_transmission = float(buildup * uncollided_transmission)

    if total_mfp > 0.0:
        eff_fractions = {
            "photoelectric": weighted_pe / total_mfp,
            "compton": weighted_co / total_mfp,
            "pair": weighted_pp / total_mfp,
        }
    else:
        eff_fractions = {"photoelectric": 0.0, "compton": 0.0, "pair": 0.0}

    return {
        "energy_mev": float(energy_mev),
        "total_thickness_cm": float(total_thickness_cm),
        "total_areal_density_g_cm2": float(total_areal_density),
        "total_mfp": float(total_mfp),
        "uncollided_transmission": uncollided_transmission,
        "buildup_factor": float(buildup),
        "total_transmission": total_transmission,
        "attenuation_factor": float(1.0 / total_transmission) if total_transmission > 0 else float("inf"),
        "interaction_fractions": eff_fractions,
        "layers": layer_details,
    }


def attenuate_neutrons(layers: Sequence[ShieldLayer]) -> Dict[str, object]:
    """Two-group macroscopic fast-neutron removal & thermal-capture attenuation model.

    Models:
    - Fast-neutron removal transmission: ``T_fast = exp(-sum Sigma_R_i * x_i)``
    - Thermal-neutron capture attenuation: ``T_th = exp(-sum Sigma_a_i * x_i)``
    - Hydrogenous moderation index and capture-gamma engineering advisory.
    """
    total_removal_mfp = 0.0
    total_thermal_mfp = 0.0
    hydrogenous_cm = 0.0
    borated_cm = 0.0
    outer_high_z_cm = 0.0

    seen_hydrogenous = False
    for layer in layers:
        if layer.thickness_cm <= 0.0:
            continue
        mat = get_material(layer.material)
        total_removal_mfp += mat.neutron_removal_cm1 * layer.thickness_cm
        total_thermal_mfp += mat.thermal_absorption_cm1 * layer.thickness_cm
        if mat.key in ("water", "borated_pe"):
            hydrogenous_cm += layer.thickness_cm
            seen_hydrogenous = True
        if mat.key == "borated_pe":
            borated_cm += layer.thickness_cm
        if seen_hydrogenous and mat.z_eff >= 26.0:
            outer_high_z_cm += layer.thickness_cm

    fast_transmission = float(np.exp(-total_removal_mfp))
    thermal_transmission = float(np.exp(-total_thermal_mfp))

    if hydrogenous_cm < 5.0:
        advisory = (
            "Insufficient hydrogenous moderation (<5 cm H2O/BPE): high-Z layers alone "
            "cannot thermalize fast neutrons efficiently."
        )
    elif borated_cm < 2.0 and outer_high_z_cm < 1.0:
        advisory = (
            "Hydrogenous moderation present without boron or outer gamma shield: "
            "expect 2.22 MeV H(n,gamma)D capture photons."
        )
    else:
        advisory = (
            "Balanced multi-layer neutron/gamma shield: fast moderation + boron capture "
            "(0.478 MeV soft gamma) + high-Z capture-gamma attenuation."
        )

    return {
        "fast_removal_mfp": float(total_removal_mfp),
        "fast_transmission": fast_transmission,
        "thermal_absorption_mfp": float(total_thermal_mfp),
        "thermal_transmission": thermal_transmission,
        "hydrogenous_thickness_cm": float(hydrogenous_cm),
        "borated_thickness_cm": float(borated_cm),
        "advisory": advisory,
    }


def composite_shield_profile(
    layers: Sequence[ShieldLayer],
    energy_mev: float,
    points_per_layer: int = 40,
    buildup_method: str = "broder",
) -> Dict[str, np.ndarray]:
    """Sample depth-resolved photon & fast-neutron transmission across a layered shield."""
    depths = [0.0]
    t_gamma_uncollided = [1.0]
    t_gamma_broad = [1.0]
    t_neutron_fast = [1.0]
    buildup_curve = [1.0]

    prefix_layers: List[ShieldLayer] = []
    cum_depth = 0.0

    for layer in layers:
        if layer.thickness_cm <= 0.0:
            continue
        xs = np.linspace(0.0, layer.thickness_cm, points_per_layer + 1)[1:]
        for dx in xs:
            cur_layers = prefix_layers + [ShieldLayer(layer.material, float(dx))]
            g = attenuate_photons(cur_layers, energy_mev, include_buildup=True, buildup_method=buildup_method)
            n = attenuate_neutrons(cur_layers)
            depths.append(cum_depth + float(dx))
            t_gamma_uncollided.append(float(g["uncollided_transmission"]))
            t_gamma_broad.append(float(g["total_transmission"]))
            buildup_curve.append(float(g["buildup_factor"]))
            t_neutron_fast.append(float(n["fast_transmission"]))
        prefix_layers.append(layer)
        cum_depth += layer.thickness_cm

    return {
        "depth_cm": np.asarray(depths, dtype=float),
        "gamma_uncollided": np.asarray(t_gamma_uncollided, dtype=float),
        "gamma_broad": np.asarray(t_gamma_broad, dtype=float),
        "buildup": np.asarray(buildup_curve, dtype=float),
        "neutron_fast": np.asarray(t_neutron_fast, dtype=float),
    }
