"""Point-Source Gamma Dosimetry, ICRP-74 Conversion & ALARA Protection Module.

Implements:
- Nuclear decay & gamma-line library (Co-60, Cs-137, I-131, Ir-192, N-16 / 6 MeV prompt gamma).
- ICRP Publication 74 (Table A.1, AP geometry) photon fluence-to-effective-dose
  conversion coefficient h_E(E) in pSv * cm^2 via log-log interpolation.
- Unshielded & multi-layer shielded point isotropic source effective dose rate (uSv/h):
      H_dot = sum_i [ (A * y_i / (4 pi r^2)) * T_i(E_i) * h_E(E_i) * 3.6e-3 ]
  where A is in Bq, r in cm, h_E in pSv*cm^2, and 3.6e-3 converts pSv/s -> uSv/h.
- ALARA Time-Distance-Shielding triad calculators (stay time, safe stand-off distance,
  ICRP-103 / GB 18871-2002 zone classification).
- Radiological decontamination decay, purification Decontamination Factor (DF),
  and immobilized wasteform shielding assessment.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple, Union
import numpy as np

from .attenuation import ShieldLayer, attenuate_photons


@dataclass(frozen=True)
class Isotope:
    """Gamma-emitting radionuclide specification (ICRP-107 / NNDC nuclear data)."""

    key: str
    symbol: str
    name: str
    name_zh: str
    half_life_seconds: float
    half_life_label: str
    gamma_lines: Tuple[Tuple[float, float], ...]  # (energy_mev, yield_per_decay)
    application: str


SECONDS_PER_DAY = 86400.0
SECONDS_PER_YEAR = 365.2425 * SECONDS_PER_DAY

ISOTOPES: Dict[str, Isotope] = {
    "co60": Isotope(
        key="co60",
        symbol="60Co",
        name="Cobalt-60",
        name_zh="钴-60 (⁶⁰Co)",
        half_life_seconds=5.2714 * SECONDS_PER_YEAR,
        half_life_label="5.271 yr",
        gamma_lines=((1.1732, 0.9985), (1.3325, 0.9998)),
        application="Industrial radiography, teletherapy, reactor structural activation",
    ),
    "cs137": Isotope(
        key="cs137",
        symbol="137Cs",
        name="Cesium-137 (137mBa)",
        name_zh="铯-137 (¹³⁷Cs)",
        half_life_seconds=30.08 * SECONDS_PER_YEAR,
        half_life_label="30.08 yr",
        gamma_lines=((0.6617, 0.8510),),
        application="Major fission product, calibration standard, environmental remediation target",
    ),
    "i131": Isotope(
        key="i131",
        symbol="131I",
        name="Iodine-131",
        name_zh="碘-131 (¹³¹I)",
        half_life_seconds=8.025 * SECONDS_PER_DAY,
        half_life_label="8.025 d",
        gamma_lines=((0.3645, 0.8150), (0.6370, 0.0716), (0.2843, 0.0612)),
        application="Nuclear medicine thyroid therapy, short-lived volatile fission product",
    ),
    "ir192": Isotope(
        key="ir192",
        symbol="192Ir",
        name="Iridium-192",
        name_zh="铱-192 (¹⁹²Ir)",
        half_life_seconds=73.83 * SECONDS_PER_DAY,
        half_life_label="73.83 d",
        gamma_lines=(
            (0.3165, 0.8280),
            (0.4681, 0.4780),
            (0.3085, 0.2970),
            (0.2960, 0.2870),
            (0.6044, 0.0820),
        ),
        application="Weld NDT radiography, HDR brachytherapy",
    ),
    "n16": Isotope(
        key="n16",
        symbol="16N",
        name="Nitrogen-16 (Prompt 6 MeV)",
        name_zh="氮-16 瞬发 6 MeV γ (¹⁶N)",
        half_life_seconds=7.13,
        half_life_label="7.13 s",
        gamma_lines=((6.129, 0.6700), (7.115, 0.0490)),
        application="PWR primary coolant O-16(n,p)N-16 high-energy gamma source",
    ),
}

# ICRP Publication 74 (Table A.1) photon fluence-to-effective-dose conversion
# coefficients h_E(E) for Antero-Posterior (AP) irradiation geometry (pSv * cm^2).
_ICRP74_E_MEV = np.array(
    [
        0.05, 0.06, 0.08, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60,
        0.80, 1.00, 1.50, 2.00, 3.00, 4.00, 5.00, 6.00, 8.00, 10.00,
    ],
    dtype=float,
)
_ICRP74_HE_PSV_CM2 = np.array(
    [
        0.380, 0.400, 0.407, 0.417, 0.568, 0.802, 1.300, 1.800, 2.270, 2.730,
        3.600, 4.390, 6.130, 7.640, 10.20, 12.50, 14.70, 16.70, 20.80, 24.90,
    ],
    dtype=float,
)


def get_isotope(isotope: str) -> Isotope:
    """Resolve radionuclide by canonical key (case-insensitive)."""
    key = isotope.strip().lower().replace("-", "").replace("_", "")
    if key not in ISOTOPES:
        raise KeyError(f"Unknown isotope '{isotope}'. Available: {list(ISOTOPES.keys())}")
    return ISOTOPES[key]


def icrp74_conversion(energy_mev: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
    """Return ICRP-74 AP fluence-to-effective-dose coefficient h_E(E) in pSv * cm^2."""
    e = np.asarray(energy_mev, dtype=float)
    if np.any(e < 0.05 - 1e-9) or np.any(e > 10.0 + 1e-9):
        raise ValueError(f"Energy must be in [0.05, 10.0] MeV; got [{e.min()}, {e.max()}].")
    e_clamped = np.clip(e, 0.05, 10.0)
    val = 10.0 ** np.interp(
        np.log10(e_clamped),
        np.log10(_ICRP74_E_MEV),
        np.log10(_ICRP74_HE_PSV_CM2),
    )
    return float(val) if np.ndim(energy_mev) == 0 else val


def point_source_dose_rate(
    activity_gbq: float,
    distance_m: float,
    isotope: Optional[str] = "co60",
    custom_energy_mev: Optional[float] = None,
    custom_yield: float = 1.0,
    layers: Sequence[ShieldLayer] = (),
    include_buildup: bool = True,
    buildup_method: str = "broder",
) -> Dict[str, object]:
    """Compute unshielded and shielded effective dose rate (uSv/h) for a point source.

    Parameters
    ----------
    activity_gbq : float
        Source activity in GBq (1 GBq = 10^9 Bq).
    distance_m : float
        Source-to-receptor distance in meters (must be > 0).
    isotope : str or None
        Radionuclide key ('co60', 'cs137', 'i131', 'ir192', 'n16'). Ignored if
        ``custom_energy_mev`` is provided.
    custom_energy_mev : float or None
        Monoenergetic gamma energy in MeV (overrides ``isotope``).
    custom_yield : float
        Emission yield per decay for a monoenergetic source.
    layers : Sequence[ShieldLayer]
        Shield slabs interposed along the ray path.
    include_buildup : bool
        Include broad-beam Taylor/Broder buildup factor.
    buildup_method : str
        ``'broder'`` or ``'kitazume'``.
    """
    if activity_gbq < 0.0:
        raise ValueError("Activity must be non-negative.")
    if distance_m <= 0.0:
        raise ValueError("Distance must be strictly positive (m).")

    if custom_energy_mev is not None:
        lines: Sequence[Tuple[float, float]] = ((float(custom_energy_mev), float(custom_yield)),)
        source_label = f"Monoenergetic {custom_energy_mev:.3f} MeV"
    else:
        assert isotope is not None
        iso = get_isotope(isotope)
        lines = iso.gamma_lines
        source_label = f"{iso.symbol} ({iso.name})"

    activity_bq = activity_gbq * 1.0e9
    r_cm = distance_m * 100.0
    geom_factor = activity_bq / (4.0 * np.pi * r_cm * r_cm)  # decays / (cm^2 * s)
    psv_per_s_to_usv_per_h = 3.6e-3  # 3600 s/h * 1e-6 uSv/pSv

    unshielded_total = 0.0
    shielded_uncollided_total = 0.0
    shielded_broad_total = 0.0
    line_breakdown: List[Dict[str, float]] = []

    weighted_buildup_num = 0.0
    weighted_mfp_num = 0.0
    weighted_pe = 0.0
    weighted_co = 0.0
    weighted_pp = 0.0

    for energy_mev, y_i in lines:
        phi_0 = geom_factor * y_i
        h_e = float(icrp74_conversion(energy_mev))
        dose_0 = phi_0 * h_e * psv_per_s_to_usv_per_h

        att = attenuate_photons(
            layers,
            energy_mev=energy_mev,
            include_buildup=include_buildup,
            buildup_method=buildup_method,
        )
        t_unc = float(att["uncollided_transmission"])
        t_broad = float(att["total_transmission"])
        b_eff = float(att["buildup_factor"])
        mfp_tot = float(att["total_mfp"])
        fracs = att["interaction_fractions"]
        assert isinstance(fracs, dict)

        dose_unc = dose_0 * t_unc
        dose_broad = dose_0 * t_broad

        unshielded_total += dose_0
        shielded_uncollided_total += dose_unc
        shielded_broad_total += dose_broad

        weighted_buildup_num += dose_unc * b_eff
        weighted_mfp_num += dose_0 * mfp_tot
        weighted_pe += dose_0 * float(fracs["photoelectric"])
        weighted_co += dose_0 * float(fracs["compton"])
        weighted_pp += dose_0 * float(fracs["pair"])

        line_breakdown.append(
            {
                "energy_mev": float(energy_mev),
                "yield": float(y_i),
                "icrp74_psv_cm2": h_e,
                "unshielded_usv_h": float(dose_0),
                "shielded_uncollided_usv_h": float(dose_unc),
                "shielded_usv_h": float(dose_broad),
                "buildup_factor": b_eff,
                "mfp": mfp_tot,
            }
        )

    eff_transmission = (
        shielded_broad_total / unshielded_total if unshielded_total > 0.0 else 1.0
    )
    eff_buildup = (
        weighted_buildup_num / shielded_uncollided_total
        if shielded_uncollided_total > 0.0
        else 1.0
    )
    eff_mfp = weighted_mfp_num / unshielded_total if unshielded_total > 0.0 else 0.0

    if unshielded_total > 0.0:
        eff_fracs = {
            "photoelectric": weighted_pe / unshielded_total,
            "compton": weighted_co / unshielded_total,
            "pair": weighted_pp / unshielded_total,
        }
    else:
        eff_fracs = {"photoelectric": 0.0, "compton": 0.0, "pair": 0.0}

    return {
        "source": source_label,
        "activity_gbq": float(activity_gbq),
        "distance_m": float(distance_m),
        "unshielded_usv_h": float(unshielded_total),
        "shielded_uncollided_usv_h": float(shielded_uncollided_total),
        "shielded_usv_h": float(shielded_broad_total),
        "transmission": float(eff_transmission),
        "effective_buildup": float(eff_buildup),
        "effective_mfp": float(eff_mfp),
        "interaction_fractions": eff_fracs,
        "alara_status": alara_classification(shielded_broad_total),
        "lines": line_breakdown,
    }


def alara_stay_time_hours(
    dose_rate_usv_h: float,
    dose_budget_msv: float = 20.0,
) -> float:
    """Compute maximum permitted stay time (hours) before reaching a dose budget (mSv).

    Default budget 20 mSv corresponds to the ICRP-103 / GB 18871-2002 annual
    occupational effective dose limit (5-year average).
    """
    if dose_rate_usv_h < 0.0 or dose_budget_msv < 0.0:
        raise ValueError("Dose rate and budget must be non-negative.")
    if dose_rate_usv_h == 0.0:
        return float("inf")
    return float((dose_budget_msv * 1000.0) / dose_rate_usv_h)


def alara_safe_distance_m(
    current_dose_rate_usv_h: float,
    current_distance_m: float,
    target_dose_rate_usv_h: float = 2.5,
) -> float:
    """Compute inverse-square stand-off distance (m) to achieve target dose rate.

    Default target 2.5 uSv/h is a standard nuclear facility public/uncontrolled
    boundary design threshold (GB 18871 / ICRP ALARA practice).
    """
    if current_distance_m <= 0.0 or target_dose_rate_usv_h <= 0.0:
        raise ValueError("Distance and target dose rate must be strictly positive.")
    if current_dose_rate_usv_h <= 0.0:
        return 0.0
    return float(current_distance_m * np.sqrt(current_dose_rate_usv_h / target_dose_rate_usv_h))


def alara_classification(dose_rate_usv_h: float) -> Dict[str, str]:
    """Classify an external effective dose rate according to ICRP-103 / GB 18871 zones."""
    if dose_rate_usv_h <= 0.5:
        return {
            "level": "PUBLIC_NOMINAL",
            "label_en": "Public Safe / Nominal",
            "label_zh": "公众安全区（接近本底）",
            "severity": "safe",
        }
    if dose_rate_usv_h <= 2.5:
        return {
            "level": "UNCONTROLLED_LIMIT",
            "label_en": "Uncontrolled Area Design Limit",
            "label_zh": "非限制区设计限值内",
            "severity": "safe",
        }
    if dose_rate_usv_h <= 7.5:
        return {
            "level": "SUPERVISED",
            "label_en": "Supervised Radiation Area",
            "label_zh": "监督区（需剂量监测）",
            "severity": "caution",
        }
    if dose_rate_usv_h <= 100.0:
        return {
            "level": "CONTROLLED",
            "label_en": "Controlled Radiation Area",
            "label_zh": "控制区（严格 ALARA 管控）",
            "severity": "warning",
        }
    if dose_rate_usv_h <= 1000.0:
        return {
            "level": "HIGH_RADIATION",
            "label_en": "High Radiation Area (>100 uSv/h)",
            "label_zh": "高辐射区（禁止长时间停留）",
            "severity": "danger",
        }
    return {
        "level": "EXCLUSION_ALERT",
        "label_en": "Exclusion / Extreme Dose Alert (>1 mSv/h)",
        "label_zh": "极高剂量警报（需远程屏蔽操作）",
        "severity": "danger",
    }


def decontamination_assessment(
    isotope: str,
    initial_activity_gbq: float,
    decay_days: float = 0.0,
    decontamination_factor: float = 100.0,
    containment_layers: Sequence[ShieldLayer] = (),
    inspection_distance_m: float = 1.0,
) -> Dict[str, object]:
    """Assess radiological decontamination via radioactive decay, DF purification & shielding.

    Models multi-stage remediation workflows used in nuclear waste immobilization
    (e.g., selective ion exchange / borosilicate vitrification + cask shielding):
      1. Natural radioactive decay over ``decay_days``: A_decay = A_0 * exp(-lambda * t)
      2. Chemical / ion-exchange purification with Decontamination Factor DF = A_in / A_out
      3. External dose assessment of the immobilized wasteform through ``containment_layers``
    """
    if initial_activity_gbq < 0.0 or decay_days < 0.0 or decontamination_factor < 1.0:
        raise ValueError("Require initial_activity >= 0, decay_days >= 0, DF >= 1.")

    iso = get_isotope(isotope)
    decay_const = np.log(2.0) / iso.half_life_seconds
    t_sec = decay_days * SECONDS_PER_DAY
    decayed_activity_gbq = float(initial_activity_gbq * np.exp(-decay_const * t_sec))
    residual_effluent_gbq = float(decayed_activity_gbq / decontamination_factor)
    immobilized_waste_gbq = float(decayed_activity_gbq - residual_effluent_gbq)

    before_dose = point_source_dose_rate(
        activity_gbq=initial_activity_gbq,
        distance_m=inspection_distance_m,
        isotope=iso.key,
        layers=(),
    )
    effluent_dose = point_source_dose_rate(
        activity_gbq=residual_effluent_gbq,
        distance_m=inspection_distance_m,
        isotope=iso.key,
        layers=(),
    )
    wasteform_dose = point_source_dose_rate(
        activity_gbq=immobilized_waste_gbq,
        distance_m=inspection_distance_m,
        isotope=iso.key,
        layers=containment_layers,
    )

    return {
        "isotope": iso.symbol,
        "initial_activity_gbq": float(initial_activity_gbq),
        "decay_days": float(decay_days),
        "decayed_activity_gbq": decayed_activity_gbq,
        "decontamination_factor": float(decontamination_factor),
        "removal_efficiency_pct": float(100.0 * (1.0 - 1.0 / decontamination_factor)),
        "residual_effluent_gbq": residual_effluent_gbq,
        "immobilized_waste_gbq": immobilized_waste_gbq,
        "initial_dose_usv_h": float(before_dose["unshielded_usv_h"]),
        "purified_effluent_dose_usv_h": float(effluent_dose["unshielded_usv_h"]),
        "shielded_wasteform_dose_usv_h": float(wasteform_dose["shielded_usv_h"]),
        "wasteform_alara_status": wasteform_dose["alara_status"],
    }
