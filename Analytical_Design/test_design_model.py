import copy
import unittest
from design_model import BASE, geometry, thermal

class ReportRegression(unittest.TestCase):
    def test_geometry(self):
        g=geometry(BASE)
        for key,expected in {"poles":24,"D_mm":2521,"D_rotor_tip_mm":2511,"D_outer_mm":2951,
                             "L_iron_mm":330,"L_effective_mm":372.857143,"packet_count":7,
                             "gap_edge_mm":13.06563,"turns_branch":240,"active_per_slot":16,
                             "stator_turn_mm":2042.4,"rotor_yoke_OD_mm":2117,"rotor_yoke_ID_mm":1907,
                             "A_channel_m2":.2807973,"A_rotor_air_m2":.20786849}.items():
            self.assertAlmostEqual(g[key],expected,places=5,msg=key)
    def test_thermal_candidate(self):
        t=thermal(BASE,15)
        self.assertAlmostEqual(t["flow_m3_s"],9.827906,places=4)
        self.assertAlmostEqual(t["rotor"]["max_C"],115.0039,delta=.02)
        self.assertAlmostEqual(t["stator"]["max_C"],80.4205,delta=.02)
        self.assertAlmostEqual(t["known_loss_no_fan_kW"],118.015009,delta=.02)
        self.assertAlmostEqual(t["efficiency_with_fan_pct"],94.3814,delta=.002)
        for key in ("rotor","stator"):
            self.assertAlmostEqual(t[key]["junction_residual_K"],0,places=8)
            self.assertAlmostEqual(t[key]["gradient_residual_K_m"],0,places=8)
        self.assertTrue(t["rotor_criterion_met"])
    def test_cases(self):
        self.assertFalse(thermal(BASE,5)["rotor_criterion_met"])
        self.assertTrue(thermal(BASE,15,"margin")["rotor_criterion_met"])
        self.assertFalse(thermal(BASE,15,"maximum")["rotor_criterion_met"])
    def test_baseline_snapshot(self):
        self.assertEqual(BASE["geometry"]["air_gap_mm"],5)
        self.assertEqual(BASE["rated"]["S_kVA"],2650)
    def test_geometry_change_guard(self):
        c=copy.deepcopy(BASE)
        c["geometry"]["air_gap_mm"]=6
        self.assertEqual(geometry(c)["D_rotor_tip_mm"],2509)
        with self.assertRaises(ValueError):
            thermal(c)
if __name__=="__main__":
    unittest.main()
