"""Relativistic Cherenkov Radiation & Frank-Tamm Electrodynamics Module.

Implements exact relativistic kinematics and Cherenkov radiation theory:
- Lorentz factor:             gamma = 1 + E_k / (m_0 c^2)
- Dimensionless velocity:     beta = sqrt(1 - 1 / gamma^2)
- Cherenkov threshold:        E_th = m_0 c^2 * (n / sqrt(n^2 - 1) - 1)
    (~0.262 MeV for e^- in H2O at n = 1.333; ~0.264 MeV at n = 1.330)
- Mach-cone half-angle:       theta_c = arccos(1 / (n * beta))
    (~41.4 deg as beta -> 1 in water)
- Frank-Tamm photon yield:    d^2N / (dx dlambda) = (2 pi alpha z^2 / lambda^2) * (1 - 1 / (n^2 beta^2))
- Frank-Tamm energy density:  d^2E / (dx dlambda) = (h c / lambda) * d^2N / (dx dlambda)  (~ 1 / lambda^3)

Explains quantitatively why submerged nuclear reactor cores radiate an iconic
deep electric-blue Cherenkov glow in the visible spectrum (380 - 700 nm).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Union
import numpy as np

# CODATA 2018 fundamental constants
ELECTRON_MASS_MEV: float = 0.51099895
MUON_MASS_MEV: float = 105.6583755
PROTON_MASS_MEV: float = 938.27208816
ALPHA_FINE: float = 1.0 / 137.035999084
HC_EV_NM: float = 1239.841984332  # h * c in eV * nm


@dataclass(frozen=True)
class DielectricMedium:
    """Optical dielectric medium for Cherenkov radiation analysis."""

    key: str
    name: str
    name_zh: str
    refractive_index: float
    density_g_cm3: float
    cauchy_b_nm2: float  # Optional weak normal dispersion coefficient B in n(lam) = n0 + B/lam^2


DIELECTRICS: Dict[str, DielectricMedium] = {
    "water": DielectricMedium(
        key="water",
        name="Light Water (H2O)",
        name_zh="轻水反应堆池水 (H₂O)",
        refractive_index=1.333,
        density_g_cm3=1.00,
        cauchy_b_nm2=3090.0,
    ),
    "heavy_water": DielectricMedium(
        key="heavy_water",
        name="Heavy Water (D2O)",
        name_zh="重水 (D₂O)",
        refractive_index=1.328,
        density_g_cm3=1.105,
        cauchy_b_nm2=2950.0,
    ),
    "aerogel": DielectricMedium(
        key="aerogel",
        name="Silica Aerogel",
        name_zh="二氧化硅气凝胶",
        refractive_index=1.050,
        density_g_cm3=0.22,
        cauchy_b_nm2=520.0,
    ),
    "flint_glass": DielectricMedium(
        key="flint_glass",
        name="Lead Flint Glass (SF57)",
        name_zh="重火石铅玻璃 (SF57)",
        refractive_index=1.620,
        density_g_cm3=3.60,
        cauchy_b_nm2=11800.0,
    ),
}


def lorentz_gamma(
    kinetic_energy_mev: Union[float, np.ndarray],
    rest_mass_mev: float = ELECTRON_MASS_MEV,
) -> Union[float, np.ndarray]:
    """Compute relativistic Lorentz factor gamma = 1 + E_k / (m_0 c^2)."""
    ek = np.asarray(kinetic_energy_mev, dtype=float)
    if np.any(ek < 0.0):
        raise ValueError("Kinetic energy must be non-negative.")
    if rest_mass_mev <= 0.0:
        raise ValueError("Rest mass energy must be positive.")
    g = 1.0 + ek / rest_mass_mev
    return float(g) if np.ndim(kinetic_energy_mev) == 0 else g


def relativistic_beta(
    kinetic_energy_mev: Union[float, np.ndarray],
    rest_mass_mev: float = ELECTRON_MASS_MEV,
) -> Union[float, np.ndarray]:
    """Compute dimensionless particle speed beta = v / c = sqrt(1 - 1 / gamma^2)."""
    g = lorentz_gamma(kinetic_energy_mev, rest_mass_mev=rest_mass_mev)
    g_arr = np.asarray(g, dtype=float)
    b = np.sqrt(np.maximum(0.0, 1.0 - 1.0 / (g_arr * g_arr)))
    return float(b) if np.ndim(kinetic_energy_mev) == 0 else b


def cherenkov_threshold_mev(
    refractive_index: float,
    rest_mass_mev: float = ELECTRON_MASS_MEV,
) -> float:
    """Compute Cherenkov threshold kinetic energy E_th = m_0 c^2 * (n / sqrt(n^2 - 1) - 1)."""
    if refractive_index <= 1.0:
        raise ValueError(f"Refractive index must exceed 1.0 for Cherenkov emission; got {refractive_index}.")
    gamma_th = refractive_index / np.sqrt(refractive_index * refractive_index - 1.0)
    return float(rest_mass_mev * (gamma_th - 1.0))


def cherenkov_angle_rad(
    kinetic_energy_mev: float,
    refractive_index: float,
    rest_mass_mev: float = ELECTRON_MASS_MEV,
) -> float:
    """Return Cherenkov cone half-angle theta_c in radians (0.0 if below threshold)."""
    if refractive_index <= 1.0:
        raise ValueError(f"Refractive index must exceed 1.0; got {refractive_index}.")
    beta = float(relativistic_beta(kinetic_energy_mev, rest_mass_mev=rest_mass_mev))
    if beta * refractive_index <= 1.0:
        return 0.0
    cos_theta = min(1.0, 1.0 / (refractive_index * beta))
    return float(np.arccos(cos_theta))


def cherenkov_angle_deg(
    kinetic_energy_mev: float,
    refractive_index: float,
    rest_mass_mev: float = ELECTRON_MASS_MEV,
) -> float:
    """Return Cherenkov cone half-angle theta_c in degrees (0.0 if below threshold)."""
    return float(np.degrees(cherenkov_angle_rad(kinetic_energy_mev, refractive_index, rest_mass_mev)))


def frank_tamm_spectrum(
    wavelength_nm: Union[float, np.ndarray],
    kinetic_energy_mev: float,
    refractive_index: float,
    charge_z: int = 1,
    rest_mass_mev: float = ELECTRON_MASS_MEV,
) -> Dict[str, Union[float, np.ndarray]]:
    """Evaluate the Frank-Tamm Cherenkov spectral photon & energy yield.

    Formula (per cm of particle path length and per nm of wavelength):
        d^2N / (dx dlambda) = (2 * pi * alpha * z^2 / lambda^2) * (1 - 1 / (n^2 * beta^2))

    Returns
    -------
    dict with:
        - ``photons_per_cm_nm`` : d^2N / (dx dlambda) in photons / (cm * nm)
        - ``energy_ev_per_cm_nm`` : d^2E / (dx dlambda) in eV / (cm * nm) (~ lambda^-3)
        - ``sin2_theta`` : 1 - 1 / (n^2 beta^2), or 0.0 below threshold
        - ``beta`` : relativistic velocity ratio v / c
        - ``above_threshold`` : bool
    """
    lam_nm = np.asarray(wavelength_nm, dtype=float)
    if np.any(lam_nm <= 0.0):
        raise ValueError("Wavelength must be strictly positive (nm).")
    if refractive_index <= 1.0:
        raise ValueError(f"Refractive index must exceed 1.0; got {refractive_index}.")

    beta = float(relativistic_beta(kinetic_energy_mev, rest_mass_mev=rest_mass_mev))
    above = (refractive_index * beta) > 1.0
    sin2_theta = max(0.0, 1.0 - 1.0 / ((refractive_index * beta) ** 2)) if above else 0.0

    # Unit conversion: lambda in m is lam_nm * 1e-9.
    # (1 / lambda_m^2) * (1e-2 m/cm) * (1e-9 m/nm) = 1e7 / lam_nm^2 [1 / (cm * nm)]
    factor = 2.0 * np.pi * ALPHA_FINE * (charge_z ** 2) * sin2_theta * 1.0e7
    dn_dx_dlam = factor / (lam_nm ** 2)
    photon_energy_ev = HC_EV_NM / lam_nm
    de_dx_dlam = dn_dx_dlam * photon_energy_ev

    if np.ndim(wavelength_nm) == 0:
        return {
            "photons_per_cm_nm": float(dn_dx_dlam),
            "energy_ev_per_cm_nm": float(de_dx_dlam),
            "sin2_theta": float(sin2_theta),
            "beta": float(beta),
            "above_threshold": bool(above),
        }

    return {
        "photons_per_cm_nm": dn_dx_dlam,
        "energy_ev_per_cm_nm": de_dx_dlam,
        "sin2_theta": float(sin2_theta),
        "beta": float(beta),
        "above_threshold": bool(above),
    }


def integrated_cherenkov_yield(
    kinetic_energy_mev: float,
    refractive_index: float,
    lambda_min_nm: float = 380.0,
    lambda_max_nm: float = 700.0,
    charge_z: int = 1,
    rest_mass_mev: float = ELECTRON_MASS_MEV,
) -> Dict[str, float]:
    """Analytic integral of Frank-Tamm yield over [lambda_min_nm, lambda_max_nm].

    Integral of 1/lambda^2 from lambda_1 to lambda_2 is (1/lambda_1 - 1/lambda_2).
    """
    if lambda_min_nm <= 0.0 or lambda_max_nm <= lambda_min_nm:
        raise ValueError("Require 0 < lambda_min_nm < lambda_max_nm.")
    beta = float(relativistic_beta(kinetic_energy_mev, rest_mass_mev=rest_mass_mev))
    gamma = float(lorentz_gamma(kinetic_energy_mev, rest_mass_mev=rest_mass_mev))
    e_th = cherenkov_threshold_mev(refractive_index, rest_mass_mev=rest_mass_mev)
    above = (refractive_index * beta) > 1.0
    sin2_theta = max(0.0, 1.0 - 1.0 / ((refractive_index * beta) ** 2)) if above else 0.0
    theta_deg = cherenkov_angle_deg(kinetic_energy_mev, refractive_index, rest_mass_mev=rest_mass_mev)

    # photons / cm = 2*pi*alpha*z^2*sin^2(theta) * 1e7 * (1/lam_min - 1/lam_max)
    photons_per_cm = (
        2.0 * np.pi * ALPHA_FINE * (charge_z ** 2) * sin2_theta * 1.0e7
        * (1.0 / lambda_min_nm - 1.0 / lambda_max_nm)
    )
    # energy (eV/cm) = integral of (hc / lam^3) dlam = 0.5 * hc * (1/lam_min^2 - 1/lam_max^2)
    energy_ev_per_cm = (
        2.0 * np.pi * ALPHA_FINE * (charge_z ** 2) * sin2_theta * 1.0e7
        * 0.5 * HC_EV_NM * (1.0 / (lambda_min_nm ** 2) - 1.0 / (lambda_max_nm ** 2))
    )

    return {
        "gamma": gamma,
        "beta": beta,
        "threshold_mev": e_th,
        "above_threshold": bool(above),
        "theta_deg": theta_deg,
        "sin2_theta": sin2_theta,
        "photons_per_cm": float(photons_per_cm),
        "energy_ev_per_cm": float(energy_ev_per_cm),
    }
