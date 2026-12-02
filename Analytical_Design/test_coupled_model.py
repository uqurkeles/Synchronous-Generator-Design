import copy
import unittest
from design_model import BASE,thermal
from coupled_model import coupled
from loss_model import losses

class CoupledRegression(unittest.TestCase):
    def test_reference(self):
        a=coupled(BASE)
        th=a["thermal"]; loss=a["loss"]
        self.assertAlmostEqual(th["rotor"]["max_C"],114.48,delta=.03)
        self.assertAlmostEqual(th["stator"]["max_C"],80.01,delta=.03)
        self.assertAlmostEqual(loss["known_loss_W"]/1000,125.59,delta=.08)
        self.assertAlmostEqual(loss["system_efficiency_pct"],94.408,delta=.005)
        self.assertAlmostEqual(loss["operating_point"]["field_A"],127.005,delta=.01)
        self.assertTrue(a["rotor_criterion_met"])
        self.assertLess(a["temperature_residual_K"],1e-8)
        for k,v in th["residual_W"].items():
            self.assertAlmostEqual(v,0,delta=.001,msg=k)
        for part in ("stator","rotor"):
            self.assertAlmostEqual(th[part]["junction_residual_K"],0,places=8)
            self.assertAlmostEqual(th[part]["gradient_residual_K_m"],0,places=8)
    def test_cases(self):
        self.assertFalse(coupled(BASE,speed=5)["rotor_criterion_met"])
        self.assertTrue(coupled(BASE,margin=.05)["rotor_criterion_met"])
        self.assertFalse(coupled(BASE,voltage=6615,margin=.05)["rotor_criterion_met"])
        self.assertLess(coupled(BASE,speed=20)["thermal"]["rotor"]["max_C"],coupled(BASE)["thermal"]["rotor"]["max_C"])
    def test_air_and_load(self):
        a=coupled(BASE);b=coupled(BASE,include_metal_air=True)
        self.assertGreater(b["thermal"]["stator"]["max_C"],a["thermal"]["stator"]["max_C"])
        c=coupled(BASE,load=0)
        self.assertEqual(c["loss"]["stator"]["total_W"],0)
        self.assertGreater(c["loss"]["rotor_copper_W"],0)
        self.assertLess(coupled(BASE,load=.5)["thermal"]["rotor"]["max_C"],a["thermal"]["rotor"]["max_C"])
    def test_local_ac_temperature(self):
        a=losses(BASE);b=losses(BASE,stator_ac_C=100)
        self.assertEqual(a["stator"]["dc_W"],b["stator"]["dc_W"])
        self.assertAlmostEqual(b["stator"]["skin_W"]/a["stator"]["skin_W"],335/310)
    def test_legacy_and_guards(self):
        self.assertAlmostEqual(thermal(BASE)["rotor"]["max_C"],115.0039,delta=.02)
        c=copy.deepcopy(BASE);c["geometry"]["air_gap_mm"]=6
        with self.assertRaises(ValueError):
            coupled(c)
        with self.assertRaises(ValueError):
            coupled(BASE,speed=4)
if __name__=="__main__":
    unittest.main()
