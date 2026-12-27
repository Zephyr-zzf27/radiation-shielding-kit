"""NIST XCOM Photon Mass Attenuation Coefficients (0.05 - 10.0 MeV).

Tabulated photon interaction cross-sections (cm^2/g) separated into:
- Photoelectric absorption (tau / rho)
- Incoherent Compton scattering (sigma / rho)
- Pair & triplet production (kappa / rho, threshold E > 2 m_e c^2 = 1.022 MeV)

Data compiled from NIST XCOM (Berger et al., NIST Standard Reference Database 8)
and Shultis & Faw, *Radiation Shielding*.

Materials included:
- ``lead``        : Lead (Pb, Z=82, rho=11.34 g/cm^3, K-edge 0.0880 MeV)
- ``tungsten``    : Tungsten (W, Z=74, rho=19.25 g/cm^3, K-edge 0.0695 MeV)
- ``steel``       : Carbon Steel / Iron (Fe, Z=26, rho=7.87 g/cm^3)
- ``concrete``    : Ordinary NIST Concrete (Z_eff~11.6, rho=2.30 g/cm^3)
- ``water``       : Light Water (H2O, Z_eff~7.42, rho=1.00 g/cm^3)
- ``borated_pe``  : 5 wt% Borated Polyethylene (rho=0.95 g/cm^3)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple, Union
import numpy as np
from scipy.interpolate import PchipInterpolator

PAIR_THRESHOLD_MEV: float = 1.0219979  # 2 * m_e * c^2


@dataclass(frozen=True)
class MaterialData:
    """Physical and photon/neutron shielding properties for a shielding medium."""

    key: str
    name: str
    name_zh: str
    formula: str
    z_eff: float
    density_g_cm3: float
    k_edge_mev: Optional[float]
    # Fast-neutron macroscopic removal cross-section Sigma_R (cm^-1)
    neutron_removal_cm1: float
    # Thermal-neutron macroscopic absorption cross-section Sigma_a (cm^-1)
    thermal_absorption_cm1: float
    # Energy grid (MeV), strictly increasing within continuous K-edge segments
    energies_mev: Tuple[float, ...]
    # Photoelectric mass attenuation tau/rho (cm^2/g)
    tau_rho: Tuple[float, ...]
    # Incoherent Compton mass attenuation sigma/rho (cm^2/g)
    sigma_rho: Tuple[float, ...]
    # Pair + triplet production mass attenuation kappa/rho (cm^2/g)
    kappa_rho: Tuple[float, ...]


# Canonical NIST XCOM energy grids & partial mass attenuation tables (cm^2/g).
# Where a K-edge falls within [0.05, 10.0] MeV (Lead 0.088005 MeV, Tungsten 0.069525 MeV),
# the table includes explicit below-edge and above-edge breakpoints so piecewise log-log
# PCHIP interpolation preserves the exact absorption discontinuity without Gibbs ringing.

MATERIALS: Dict[str, MaterialData] = {
    "lead": MaterialData(
        key="lead",
        name="Lead (Pb)",
        name_zh="铅 (Pb)",
        formula="Pb",
        z_eff=82.0,
        density_g_cm3=11.34,
        k_edge_mev=0.088005,
        neutron_removal_cm1=0.118,
        thermal_absorption_cm1=0.0056,
        energies_mev=(
            0.05, 0.06, 0.08, 0.08800, 0.08801, 0.10, 0.15, 0.20, 0.30, 0.40,
            0.50, 0.60, 0.662, 0.80, 1.00, 1.25, 1.50, 2.00, 3.00, 4.00,
            5.00, 6.00, 8.00, 10.00,
        ),
        tau_rho=(
            7.220, 4.420, 2.020, 1.570, 7.280, 5.230, 1.800, 0.840, 0.296, 0.141,
            0.0816, 0.0535, 0.0428, 0.0285, 0.0181, 0.0119, 0.00855, 0.00516,
            0.00274, 0.00178, 0.00130, 0.00101, 0.00069, 0.00051,
        ),
        sigma_rho=(
            0.107, 0.110, 0.114, 0.115, 0.115, 0.113, 0.106, 0.0992, 0.0878, 0.0789,
            0.0715, 0.0655, 0.0623, 0.0566, 0.0504, 0.0448, 0.0405, 0.0345,
            0.0270, 0.0225, 0.0194, 0.0171, 0.0139, 0.0118,
        ),
        kappa_rho=(
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
            0.0, 0.0, 0.0, 0.0, 0.0, 0.00118, 0.00297, 0.00560,
            0.01150, 0.01690, 0.02160, 0.02570, 0.03240, 0.03780,
        ),
    ),
    "tungsten": MaterialData(
        key="tungsten",
        name="Tungsten (W)",
        name_zh="钨 (W)",
        formula="W",
        z_eff=74.0,
        density_g_cm3=19.25,
        k_edge_mev=0.069525,
        neutron_removal_cm1=0.212,
        thermal_absorption_cm1=1.150,
        energies_mev=(
            0.05, 0.06, 0.06952, 0.06953, 0.08, 0.10, 0.15, 0.20, 0.30, 0.40,
            0.50, 0.60, 0.662, 0.80, 1.00, 1.25, 1.50, 2.00, 3.00, 4.00,
            5.00, 6.00, 8.00, 10.00,
        ),
        tau_rho=(
            5.320, 3.240, 2.150, 10.70, 7.450, 4.110, 1.380, 0.630, 0.216, 0.101,
            0.0566, 0.0366, 0.0291, 0.0192, 0.0122, 0.00796, 0.00569, 0.00342,
            0.00181, 0.00117, 0.00085, 0.00066, 0.00045, 0.00033,
        ),
        sigma_rho=(
            0.109, 0.112, 0.114, 0.114, 0.115, 0.114, 0.108, 0.101, 0.0894, 0.0803,
            0.0728, 0.0667, 0.0634, 0.0576, 0.0513, 0.0456, 0.0412, 0.0351,
            0.0275, 0.0229, 0.0198, 0.0174, 0.0142, 0.0120,
        ),
        kappa_rho=(
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
            0.0, 0.0, 0.0, 0.0, 0.0, 0.00102, 0.00258, 0.00492,
            0.01020, 0.01510, 0.01940, 0.02320, 0.02930, 0.03420,
        ),
    ),
    "steel": MaterialData(
        key="steel",
        name="Steel / Iron (Fe)",
        name_zh="碳钢 / 铁 (Fe)",
        formula="Fe",
        z_eff=26.0,
        density_g_cm3=7.87,
        k_edge_mev=None,
        neutron_removal_cm1=0.168,
        thermal_absorption_cm1=0.217,
        energies_mev=(
            0.05, 0.06, 0.08, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60,
            0.662, 0.80, 1.00, 1.25, 1.50, 2.00, 3.00, 4.00, 5.00, 6.00,
            8.00, 10.00,
        ),
        tau_rho=(
            1.730, 1.005, 0.427, 0.219, 0.0637, 0.0268, 0.00807, 0.00356,
            0.00194, 0.00120, 0.00094, 0.00060, 0.00037, 0.00023, 0.00016,
            0.000095, 0.000050, 0.000033, 0.000024, 0.000019, 0.000013, 0.000010,
        ),
        sigma_rho=(
            0.135, 0.134, 0.131, 0.127, 0.119, 0.112, 0.0994, 0.0897,
            0.0817, 0.0751, 0.0715, 0.0652, 0.0591, 0.0528, 0.0478,
            0.0408, 0.0320, 0.0266, 0.0230, 0.0203, 0.0165, 0.0140,
        ),
        kappa_rho=(
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
            0.0, 0.0, 0.0, 0.00027, 0.00083, 0.00182, 0.00409,
            0.00637, 0.00845, 0.01030, 0.01340, 0.01590,
        ),
    ),
    "concrete": MaterialData(
        key="concrete",
        name="Ordinary Concrete",
        name_zh="普通屏蔽混凝土",
        formula="SiO2-CaO-H2O",
        z_eff=11.6,
        density_g_cm3=2.30,
        k_edge_mev=None,
        neutron_removal_cm1=0.086,
        thermal_absorption_cm1=0.0094,
        energies_mev=(
            0.05, 0.06, 0.08, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60,
            0.662, 0.80, 1.00, 1.25, 1.50, 2.00, 3.00, 4.00, 5.00, 6.00,
            8.00, 10.00,
        ),
        tau_rho=(
            0.197, 0.111, 0.0453, 0.0226, 0.00630, 0.00255, 0.00073, 0.00031,
            0.00017, 0.00010, 0.000079, 0.000050, 0.000031, 0.000019, 0.000014,
            0.000008, 0.000004, 0.000003, 0.000002, 0.0000016, 0.0000011, 0.0000009,
        ),
        sigma_rho=(
            0.155, 0.153, 0.149, 0.144, 0.133, 0.123, 0.107, 0.0956,
            0.0870, 0.0801, 0.0764, 0.0702, 0.0635, 0.0568, 0.0514,
            0.0439, 0.0345, 0.0287, 0.0248, 0.0219, 0.0178, 0.0151,
        ),
        kappa_rho=(
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
            0.0, 0.0, 0.0, 0.00013, 0.00039, 0.00088, 0.00201,
            0.00314, 0.00419, 0.00513, 0.00674, 0.00805,
        ),
    ),
    "water": MaterialData(
        key="water",
        name="Water (H2O)",
        name_zh="轻水 (H₂O)",
        formula="H2O",
        z_eff=7.42,
        density_g_cm3=1.00,
        k_edge_mev=None,
        neutron_removal_cm1=0.103,
        thermal_absorption_cm1=0.0222,
        energies_mev=(
            0.05, 0.06, 0.08, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60,
            0.662, 0.80, 1.00, 1.25, 1.50, 2.00, 3.00, 4.00, 5.00, 6.00,
            8.00, 10.00,
        ),
        tau_rho=(
            0.0273, 0.0151, 0.00585, 0.00276, 0.00073, 0.00029, 0.000080, 0.000034,
            0.000018, 0.000011, 0.0000085, 0.0000053, 0.0000033, 0.0000021, 0.0000015,
            0.0000009, 0.00000045, 0.00000030, 0.00000022, 0.00000017, 0.00000012, 0.00000009,
        ),
        sigma_rho=(
            0.184, 0.180, 0.172, 0.164, 0.149, 0.137, 0.119, 0.106,
            0.0968, 0.0895, 0.0856, 0.0786, 0.0707, 0.0632, 0.0572,
            0.0489, 0.0384, 0.0320, 0.0276, 0.0244, 0.0199, 0.0169,
        ),
        kappa_rho=(
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
            0.0, 0.0, 0.0, 0.000075, 0.00023, 0.00053, 0.00125,
            0.00199, 0.00269, 0.00332, 0.00441, 0.00530,
        ),
    ),
    "borated_pe": MaterialData(
        key="borated_pe",
        name="Borated Polyethylene (5% B)",
        name_zh="含硼聚乙烯 (5% B)",
        formula="(C2H4)n + 5 wt% B",
        z_eff=5.5,
        density_g_cm3=0.95,
        k_edge_mev=None,
        neutron_removal_cm1=0.118,
        thermal_absorption_cm1=1.850,
        energies_mev=(
            0.05, 0.06, 0.08, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60,
            0.662, 0.80, 1.00, 1.25, 1.50, 2.00, 3.00, 4.00, 5.00, 6.00,
            8.00, 10.00,
        ),
        tau_rho=(
            0.0135, 0.0074, 0.00285, 0.00133, 0.00035, 0.00014, 0.000038, 0.000016,
            0.0000086, 0.0000052, 0.0000040, 0.0000025, 0.0000016, 0.0000010, 0.0000007,
            0.00000042, 0.00000022, 0.00000014, 0.00000010, 0.00000008, 0.00000006, 0.00000004,
        ),
        sigma_rho=(
            0.189, 0.185, 0.177, 0.168, 0.153, 0.140, 0.122, 0.109,
            0.0992, 0.0917, 0.0877, 0.0806, 0.0725, 0.0648, 0.0587,
            0.0502, 0.0394, 0.0328, 0.0283, 0.0250, 0.0204, 0.0173,
        ),
        kappa_rho=(
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
            0.0, 0.0, 0.0, 0.000058, 0.00018, 0.00041, 0.00097,
            0.00154, 0.00208, 0.00257, 0.00342, 0.00412,
        ),
    ),
}


def get_material(material: str) -> MaterialData:
    """Return a MaterialData record by canonical key (case-insensitive)."""
    key = material.strip().lower()
    aliases = {
        "pb": "lead",
        "w": "tungsten",
        "fe": "steel",
        "iron": "steel",
        "h2o": "water",
        "bpe": "borated_pe",
        "polyethylene": "borated_pe",
        "borated-pe": "borated_pe",
    }
    key = aliases.get(key, key)
    if key not in MATERIALS:
        raise KeyError(
            f"Unknown shielding material '{material}'. Available: {list(MATERIALS.keys())}"
        )
    return MATERIALS[key]


def list_materials() -> List[str]:
    """Return canonical material keys."""
    return list(MATERIALS.keys())


class _MaterialSplineCache:
    """Piecewise log-log PCHIP interpolators respecting K-edge discontinuities."""

    def __init__(self, mat: MaterialData) -> None:
        self.mat = mat
        e = np.asarray(mat.energies_mev, dtype=float)
        tau = np.asarray(mat.tau_rho, dtype=float)
        sig = np.asarray(mat.sigma_rho, dtype=float)
        kap = np.asarray(mat.kappa_rho, dtype=float)

        # Split at K-edge if present
        if mat.k_edge_mev is not None:
            low_mask = e < mat.k_edge_mev
            high_mask = e >= mat.k_edge_mev
            self._tau_low = PchipInterpolator(np.log10(e[low_mask]), np.log10(tau[low_mask]))
            self._tau_high = PchipInterpolator(np.log10(e[high_mask]), np.log10(tau[high_mask]))
            self._sig_low = PchipInterpolator(np.log10(e[low_mask]), np.log10(sig[low_mask]))
            self._sig_high = PchipInterpolator(np.log10(e[high_mask]), np.log10(sig[high_mask]))
        else:
            self._tau_low = None
            self._tau_high = PchipInterpolator(np.log10(e), np.log10(tau))
            self._sig_low = None
            self._sig_high = PchipInterpolator(np.log10(e), np.log10(sig))

        # Pair production spline strictly above 1.25 MeV; Bethe-Heitler (E - 2 m_e c^2)^3 ramp below 1.25 MeV
        pos_mask = kap > 0.0
        self._e_kap_min = float(e[pos_mask][0])
        self._kap_at_min = float(kap[pos_mask][0])
        self._kap_spline = PchipInterpolator(
            np.log10(e[pos_mask]), np.log10(kap[pos_mask])
        )

    def evaluate(self, energy_mev: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        e = np.asarray(energy_mev, dtype=float)
        if np.any(e < 0.05 - 1e-9) or np.any(e > 10.0 + 1e-9):
            raise ValueError(
                f"Photon energy must be within [0.05, 10.0] MeV; got range [{e.min()}, {e.max()}]."
            )
        e_clamped = np.clip(e, 0.05, 10.0)
        log_e = np.log10(e_clamped)

        if self.mat.k_edge_mev is not None and self._tau_low is not None and self._sig_low is not None:
            below = e_clamped < self.mat.k_edge_mev
            tau = np.empty_like(e_clamped)
            sig = np.empty_like(e_clamped)
            if np.any(below):
                tau[below] = 10.0 ** self._tau_low(log_e[below])
                sig[below] = 10.0 ** self._sig_low(log_e[below])
            above = ~below
            if np.any(above):
                tau[above] = 10.0 ** self._tau_high(log_e[above])
                sig[above] = 10.0 ** self._sig_high(log_e[above])
        else:
            tau = 10.0 ** self._tau_high(log_e)
            sig = 10.0 ** self._sig_high(log_e)

        kap = np.zeros_like(e_clamped)
        ramp = (e_clamped > PAIR_THRESHOLD_MEV) & (e_clamped < self._e_kap_min)
        if np.any(ramp):
            # Bethe-Heitler near-threshold cubic phase-space law
            frac = (e_clamped[ramp] - PAIR_THRESHOLD_MEV) / (self._e_kap_min - PAIR_THRESHOLD_MEV)
            kap[ramp] = self._kap_at_min * (frac ** 3)
        high_kap = e_clamped >= self._e_kap_min
        if np.any(high_kap):
            kap[high_kap] = 10.0 ** self._kap_spline(log_e[high_kap])

        return tau, sig, kap


_SPLINE_CACHE: Dict[str, _MaterialSplineCache] = {
    key: _MaterialSplineCache(mat) for key, mat in MATERIALS.items()
}


def mass_attenuation(
    material: str,
    energy_mev: Union[float, np.ndarray],
    components: bool = False,
) -> Union[float, np.ndarray, Dict[str, Union[float, np.ndarray]]]:
    """Compute NIST XCOM photon mass attenuation coefficient mu/rho (cm^2/g).

    Parameters
    ----------
    material : str
        Canonical material key or alias (e.g. 'lead', 'pb', 'water', 'concrete').
    energy_mev : float or ndarray
        Photon energy in MeV within [0.05, 10.0].
    components : bool, default False
        If True, return a dict with keys ``'photoelectric'``, ``'compton'``,
        ``'pair'``, and ``'total'``.
    """
    mat = get_material(material)
    scalar = np.ndim(energy_mev) == 0
    e_arr = np.atleast_1d(np.asarray(energy_mev, dtype=float))
    tau, sig, kap = _SPLINE_CACHE[mat.key].evaluate(e_arr)
    tot = tau + sig + kap

    if scalar:
        if components:
            return {
                "photoelectric": float(tau[0]),
                "compton": float(sig[0]),
                "pair": float(kap[0]),
                "total": float(tot[0]),
            }
        return float(tot[0])

    if components:
        return {
            "photoelectric": tau,
            "compton": sig,
            "pair": kap,
            "total": tot,
        }
    return tot


def linear_attenuation(
    material: str,
    energy_mev: Union[float, np.ndarray],
) -> Union[float, np.ndarray]:
    """Compute photon linear attenuation coefficient mu = (mu/rho) * rho (cm^-1)."""
    mat = get_material(material)
    mu_rho = mass_attenuation(mat.key, energy_mev, components=False)
    return mu_rho * mat.density_g_cm3


def interaction_fractions(
    material: str,
    energy_mev: float,
) -> Dict[str, float]:
    """Return relative interaction probabilities (Photoelectric, Compton, Pair) summing to 1."""
    comp = mass_attenuation(material, energy_mev, components=True)
    assert isinstance(comp, dict)
    tot = float(comp["total"])
    return {
        "photoelectric": float(comp["photoelectric"]) / tot,
        "compton": float(comp["compton"]) / tot,
        "pair": float(comp["pair"]) / tot,
    }
