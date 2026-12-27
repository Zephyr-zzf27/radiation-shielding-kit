"""radiation-shielding-kit: Nuclear Radiation Physics, Shielding, Cherenkov & ALARA Toolkit.

Grounded in Glenn F. Knoll (Radiation Detection and Measurement),
J. Kenneth Shultis & Richard E. Faw (Radiation Shielding),
NIST XCOM photon cross-sections, ANSI/ANS-6.4.3 Taylor buildup factors,
and ICRP Publication 74 / 103 dosimetry standards.

Author: Zefeng Zhang (Zephyr-zzf27), Harbin Engineering University
"""

from .nist_xcom import (
    MATERIALS,
    MaterialData,
    get_material,
    list_materials,
    mass_attenuation,
    linear_attenuation,
    interaction_fractions,
)
from .attenuation import (
    ShieldLayer,
    taylor_buildup,
    multi_layer_buildup,
    hvl_tvl,
    attenuate_photons,
    attenuate_neutrons,
    composite_shield_profile,
)
from .cherenkov import (
    DIELECTRICS,
    DielectricMedium,
    lorentz_gamma,
    relativistic_beta,
    cherenkov_threshold_mev,
    cherenkov_angle_rad,
    cherenkov_angle_deg,
    frank_tamm_spectrum,
    integrated_cherenkov_yield,
)
from .dosimetry import (
    ISOTOPES,
    Isotope,
    icrp74_conversion,
    point_source_dose_rate,
    alara_stay_time_hours,
    alara_safe_distance_m,
    alara_classification,
    decontamination_assessment,
)

__all__ = [
    "MATERIALS",
    "MaterialData",
    "get_material",
    "list_materials",
    "mass_attenuation",
    "linear_attenuation",
    "interaction_fractions",
    "ShieldLayer",
    "taylor_buildup",
    "multi_layer_buildup",
    "hvl_tvl",
    "attenuate_photons",
    "attenuate_neutrons",
    "composite_shield_profile",
    "DIELECTRICS",
    "DielectricMedium",
    "lorentz_gamma",
    "relativistic_beta",
    "cherenkov_threshold_mev",
    "cherenkov_angle_rad",
    "cherenkov_angle_deg",
    "frank_tamm_spectrum",
    "integrated_cherenkov_yield",
    "ISOTOPES",
    "Isotope",
    "icrp74_conversion",
    "point_source_dose_rate",
    "alara_stay_time_hours",
    "alara_safe_distance_m",
    "alara_classification",
    "decontamination_assessment",
]

__version__ = "1.0.0"
