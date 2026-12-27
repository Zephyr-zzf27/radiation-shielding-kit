"""Rigorous Physics Verification Suite for radiation-shielding-kit.

Benchmarks verified against NIST XCOM, Shultis & Faw (*Radiation Shielding*),
Glenn F. Knoll (*Radiation Detection and Measurement*), ANSI/ANS-6.4.3,
CODATA/Frank-Tamm electrodynamics, and ICRP Publication 74 / 103.
"""

import math
import unittest
import numpy as np

from shielding import (
    MATERIALS,
    DIELECTRICS,
    ISOTOPES,
    ShieldLayer,
    mass_attenuation,
    linear_attenuation,
    interaction_fractions,
    taylor_buildup,
    multi_layer_buildup,
    hvl_tvl,
    attenuate_photons,
    attenuate_neutrons,
    composite_shield_profile,
    lorentz_gamma,
    relativistic_beta,
    cherenkov_threshold_mev,
    cherenkov_angle_deg,
    frank_tamm_spectrum,
    integrated_cherenkov_yield,
    icrp74_conversion,
    point_source_dose_rate,
    alara_stay_time_hours,
    alara_safe_distance_m,
    decontamination_assessment,
)


class TestNistXcom(unittest.TestCase):
    """Verify NIST XCOM cross-sections, K-edges, and HVL benchmarks."""

    def test_six_canonical_materials_present(self):
        expected = {"lead", "tungsten", "steel", "concrete", "water", "borated_pe"}
        self.assertEqual(set(MATERIALS.keys()), expected)

    def test_lead_hvl_cs137_benchmark(self):
        """Lead HVL for Cs-137 (0.662 MeV) must lie in textbook 0.55 - 0.65 cm range."""
        res = hvl_tvl("lead", 0.6617)
        self.assertGreaterEqual(res["hvl_cm"], 0.55)
        self.assertLessEqual(res["hvl_cm"], 0.65)
        self.assertAlmostEqual(res["tvl_cm"] / res["hvl_cm"], math.log(10) / math.log(2), places=6)

    def test_lead_hvl_co60_benchmark(self):
        """Lead HVL for Co-60 average energy (~1.25 MeV) must lie in 1.0 - 1.15 cm range."""
        res = hvl_tvl("lead", 1.25)
        self.assertGreaterEqual(res["hvl_cm"], 1.00)
        self.assertLessEqual(res["hvl_cm"], 1.15)

    def test_tungsten_denser_than_lead_smaller_hvl(self):
        """Tungsten (rho=19.25) provides a significantly shorter HVL than Lead at 1 MeV."""
        hvl_pb = hvl_tvl("lead", 1.0)["hvl_cm"]
        hvl_w = hvl_tvl("tungsten", 1.0)["hvl_cm"]
        self.assertLess(hvl_w, hvl_pb)
        self.assertGreater(hvl_w, 0.45)
        self.assertLess(hvl_w, 0.70)

    def test_lead_k_edge_discontinuity(self):
        """Lead K-edge at 88.005 keV produces a sharp upward jump in photoelectric absorption."""
        below = mass_attenuation("lead", 0.085, components=True)["photoelectric"]
        above = mass_attenuation("lead", 0.090, components=True)["photoelectric"]
        self.assertGreater(above / below, 3.5)

    def test_pair_production_threshold_and_lead_minimum(self):
        """Pair production is identically zero <= 2 m_e c^2 (1.021998 MeV) and causes a high-Z minimum near 3.5-4 MeV."""
        for mat in MATERIALS:
            self.assertEqual(mass_attenuation(mat, 1.0219, components=True)["pair"], 0.0)
            self.assertGreater(mass_attenuation(mat, 3.0, components=True)["pair"], 0.0)

        # Lead mu/rho should reach a minimum around 3.5-4 MeV and rise by 10 MeV
        mu_1 = mass_attenuation("lead", 1.0)
        mu_35 = mass_attenuation("lead", 3.5)
        mu_10 = mass_attenuation("lead", 10.0)
        self.assertLess(mu_35, mu_1)
        self.assertGreater(mu_10, mu_35)

    def test_interaction_dominance_regions(self):
        """Photoelectric dominates low-E high-Z; Compton dominates mid-E; Pair dominates high-E high-Z."""
        low_pb = interaction_fractions("lead", 0.15)
        mid_h2o = interaction_fractions("water", 1.0)
        high_pb = interaction_fractions("lead", 10.0)

        self.assertGreater(low_pb["photoelectric"], 0.90)
        self.assertGreater(mid_h2o["compton"], 0.99)
        self.assertGreater(high_pb["pair"], 0.70)
        for fracs in (low_pb, mid_h2o, high_pb):
            self.assertAlmostEqual(sum(fracs.values()), 1.0, places=9)


class TestAttenuationAndBuildup(unittest.TestCase):
    """Verify Beer-Lambert multi-layer composition, buildup factors, and neutron shielding."""

    def test_narrow_beam_beer_lambert_composition(self):
        """Narrow-beam transmission of stacked slabs equals the product of individual slabs."""
        l1 = ShieldLayer("water", 15.0)
        l2 = ShieldLayer("steel", 4.0)
        l3 = ShieldLayer("lead", 2.5)
        e = 1.25

        t_comb = attenuate_photons([l1, l2, l3], e, include_buildup=False)["uncollided_transmission"]
        t1 = attenuate_photons([l1], e, include_buildup=False)["uncollided_transmission"]
        t2 = attenuate_photons([l2], e, include_buildup=False)["uncollided_transmission"]
        t3 = attenuate_photons([l3], e, include_buildup=False)["uncollided_transmission"]
        self.assertAlmostEqual(t_comb, t1 * t2 * t3, places=12)

    def test_taylor_buildup_unity_at_zero_and_monotonic(self):
        """Buildup factor satisfies B(0) = 1.0 and B(mfp) >= 1.0 monotonically for all materials."""
        for mat in MATERIALS:
            for e in (0.1, 0.5, 1.0, 2.0, 6.0):
                self.assertEqual(taylor_buildup(mat, e, 0.0), 1.0)
                prev = 1.0
                for mfp in (0.5, 1.0, 2.0, 4.0, 8.0, 15.0):
                    b = taylor_buildup(mat, e, mfp)
                    self.assertGreaterEqual(b, prev)
                    self.assertGreater(b, 1.0)
                    prev = b

    def test_low_z_water_higher_buildup_than_lead_at_1mev(self):
        """At 1 MeV, Compton-dominated water exhibits much larger buildup than photoelectric-absorbing lead."""
        b_h2o = taylor_buildup("water", 1.0, 5.0)
        b_pb = taylor_buildup("lead", 1.0, 5.0)
        self.assertGreater(b_h2o, b_pb * 2.5)

    def test_broder_multilayer_buildup_consistency(self):
        """Splitting a homogeneous slab into sub-slabs yields identical Broder buildup."""
        whole = multi_layer_buildup([ShieldLayer("concrete", 30.0)], 1.0, method="broder")
        split = multi_layer_buildup(
            [ShieldLayer("concrete", 10.0), ShieldLayer("concrete", 20.0)],
            1.0,
            method="broder",
        )
        self.assertAlmostEqual(whole, split, places=10)

        # Mixed layers must satisfy B_eff >= 1.0
        mixed = multi_layer_buildup(
            [ShieldLayer("water", 15.0), ShieldLayer("lead", 3.0)],
            1.25,
            method="broder",
        )
        self.assertGreater(mixed, 1.0)

    def test_neutron_shielding_borated_pe_outperforms_lead_on_thermal_capture(self):
        """Borated PE captures thermal neutrons orders of magnitude better than Lead."""
        res_pb = attenuate_neutrons([ShieldLayer("lead", 10.0)])
        res_bpe = attenuate_neutrons([ShieldLayer("borated_pe", 10.0)])
        self.assertLess(res_bpe["thermal_transmission"], res_pb["thermal_transmission"] * 1e-6)
        self.assertIn("Insufficient hydrogenous", res_pb["advisory"])

    def test_composite_profile_monotonic_depth(self):
        """Depth-resolved profile starts at 1.0 transmission and spans exact total thickness."""
        layers = [ShieldLayer("water", 20.0), ShieldLayer("steel", 10.0), ShieldLayer("lead", 5.0)]
        prof = composite_shield_profile(layers, energy_mev=1.25, points_per_layer=10)
        self.assertAlmostEqual(prof["depth_cm"][0], 0.0)
        self.assertAlmostEqual(prof["depth_cm"][-1], 35.0)
        self.assertAlmostEqual(prof["gamma_uncollided"][0], 1.0)
        self.assertLess(prof["gamma_broad"][-1], 1e-2)


class TestCherenkovPhysics(unittest.TestCase):
    """Verify relativistic kinematics, Cherenkov threshold, cone angle, and Frank-Tamm scaling."""

    def test_water_electron_threshold_energy(self):
        """Electron Cherenkov threshold in water is ~0.262 MeV (n=1.333) / ~0.264 MeV (n=1.330)."""
        eth_1333 = cherenkov_threshold_mev(1.333)
        eth_1330 = cherenkov_threshold_mev(1.330)
        self.assertAlmostEqual(eth_1333, 0.2618, delta=0.002)
        self.assertAlmostEqual(eth_1330, 0.2641, delta=0.002)

    def test_ultra_relativistic_cone_angle_in_water(self):
        """As beta -> 1 in water (n=1.333), Cherenkov half-angle approaches arccos(1/1.333) ~ 41.4 deg."""
        theta_high = cherenkov_angle_deg(500.0, 1.333)
        self.assertAlmostEqual(theta_high, 41.40, delta=0.05)
        # Strictly zero below threshold
        self.assertEqual(cherenkov_angle_deg(0.20, 1.333), 0.0)

    def test_frank_tamm_inverse_lambda_squared_scaling(self):
        """Frank-Tamm photon spectrum scales strictly as 1/lambda^2 (and energy density as 1/lambda^3)."""
        s400 = frank_tamm_spectrum(400.0, kinetic_energy_mev=2.0, refractive_index=1.333)
        s800 = frank_tamm_spectrum(800.0, kinetic_energy_mev=2.0, refractive_index=1.333)
        self.assertTrue(s400["above_threshold"])
        self.assertAlmostEqual(s400["photons_per_cm_nm"] / s800["photons_per_cm_nm"], 4.0, places=9)
        self.assertAlmostEqual(s400["energy_ev_per_cm_nm"] / s800["energy_ev_per_cm_nm"], 8.0, places=9)

    def test_frank_tamm_analytic_integral_matches_quadrature(self):
        """Analytic integrated visible photon yield matches numerical trapezoid integration."""
        lams = np.linspace(380.0, 700.0, 4001)
        spec = frank_tamm_spectrum(lams, kinetic_energy_mev=1.5, refractive_index=1.333)
        num_photons = float(np.trapezoid(spec["photons_per_cm_nm"], lams))
        num_energy = float(np.trapezoid(spec["energy_ev_per_cm_nm"], lams))

        analytic = integrated_cherenkov_yield(1.5, 1.333, 380.0, 700.0)
        self.assertAlmostEqual(analytic["photons_per_cm"], num_photons, delta=0.05)
        self.assertAlmostEqual(analytic["energy_ev_per_cm"], num_energy, delta=0.1)
        # Classic ~180 - 250 visible photons/cm for ~1.5-5 MeV beta in water
        self.assertGreater(analytic["photons_per_cm"], 180.0)
        self.assertLess(analytic["photons_per_cm"], 260.0)


class TestDosimetryAndAlara(unittest.TestCase):
    """Verify ICRP-74 gamma constants, inverse-square law, ALARA calculators & decontamination."""

    def test_co60_and_cs137_specific_gamma_constants(self):
        """1 GBq at 1 m matches textbook specific effective dose constants (~302 uSv/h Co-60, ~73 uSv/h Cs-137)."""
        co60 = point_source_dose_rate(1.0, 1.0, isotope="co60")
        cs137 = point_source_dose_rate(1.0, 1.0, isotope="cs137")
        self.assertGreater(co60["unshielded_usv_h"], 290.0)
        self.assertLess(co60["unshielded_usv_h"], 315.0)
        self.assertGreater(cs137["unshielded_usv_h"], 68.0)
        self.assertLess(cs137["unshielded_usv_h"], 80.0)

    def test_inverse_square_law_exact_scaling(self):
        """Doubling distance reduces unshielded and slab-shielded dose rate by exactly 4x."""
        layers = [ShieldLayer("lead", 2.0)]
        d1 = point_source_dose_rate(10.0, 1.0, isotope="cs137", layers=layers)["shielded_usv_h"]
        d2 = point_source_dose_rate(10.0, 2.0, isotope="cs137", layers=layers)["shielded_usv_h"]
        d5 = point_source_dose_rate(10.0, 5.0, isotope="cs137", layers=layers)["shielded_usv_h"]
        self.assertAlmostEqual(d1 / d2, 4.0, places=9)
        self.assertAlmostEqual(d1 / d5, 25.0, places=9)

    def test_alara_stay_time_and_safe_distance(self):
        """ALARA stay time and stand-off distance satisfy exact inverse relations."""
        # 10 uSv/h for 20 mSv annual limit -> 2000 hours exactly
        self.assertAlmostEqual(alara_stay_time_hours(10.0, 20.0), 2000.0, places=9)
        # 100 uSv/h at 1 m -> 2.5 uSv/h at sqrt(40) ~ 6.3246 m
        r_safe = alara_safe_distance_m(100.0, 1.0, target_dose_rate_usv_h=2.5)
        self.assertAlmostEqual(r_safe, math.sqrt(40.0), places=9)

    def test_decontamination_assessment_activity_conservation_and_shielding(self):
        """Radioactive decay + DF purification conserves activity and reduces effluent & wasteform dose."""
        # I-131 has T_1/2 = 8.025 days -> 1 half-life reduces activity by 2x
        res = decontamination_assessment(
            isotope="i131",
            initial_activity_gbq=100.0,
            decay_days=8.025,
            decontamination_factor=1000.0,
            containment_layers=[ShieldLayer("steel", 2.0), ShieldLayer("lead", 4.0)],
            inspection_distance_m=1.0,
        )
        self.assertAlmostEqual(res["decayed_activity_gbq"], 50.0, delta=0.05)
        self.assertAlmostEqual(
            res["residual_effluent_gbq"] + res["immobilized_waste_gbq"],
            res["decayed_activity_gbq"],
            places=9,
        )
        self.assertAlmostEqual(res["removal_efficiency_pct"], 99.9, places=6)
        self.assertLess(res["purified_effluent_dose_usv_h"], res["initial_dose_usv_h"] / 1500.0)
        self.assertLess(res["shielded_wasteform_dose_usv_h"], 5.0)


if __name__ == "__main__":
    unittest.main()
