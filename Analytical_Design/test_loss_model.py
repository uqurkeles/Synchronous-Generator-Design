import copy
import unittest
from design_model import BASE
from loss_model import losses,specific_iron

class LossRegression(unittest.TestCase):
    def test_nominal(self):
        a=losses(BASE)
        for k,v in {"tooth_mass_kg":1208.449,"yoke_mass_kg":2255.436,
                    "total_W":22393.98,"surface_W":6685.92}.items():
            self.assertAlmostEqual(a["iron"][k],v,delta=.2,msg=k)
        self.assertAlmostEqual(a["stator"]["KR"],1.030462365,places=8)
        self.assertAlmostEqual(a["stator"]["total_W"],31688.606,delta=.1)
        self.assertAlmostEqual(a["known_loss_W"],113203.282,delta=1.)
        self.assertAlmostEqual(a["system_efficiency_pct"],94.931,places=3)
    def test_groups_no_double_count(self):
        a=losses(BASE);b=losses(BASE,iron_method="combined")
        self.assertAlmostEqual(a["known_loss_W"],a["no_load_group_W"]+a["load_group_W"]+a["excitation_group_W"])
        self.assertAlmostEqual(b["known_loss_W"]-a["known_loss_W"],a["iron"]["combined_W"]-a["iron"]["surface_W"])
        self.assertAlmostEqual(a["excitation_group_W"],a["rotor_copper_W"]+a["excitation_overhead_W"])
    def test_no_load_and_temperature(self):
        a=losses(BASE,load=0)
        self.assertEqual(a["stator"]["total_W"],0)
        self.assertEqual(a["front_metal_W"],0)
        self.assertGreater(a["rotor_copper_W"],0)
        self.assertEqual(a["system_efficiency_pct"],0)
        b=losses(BASE);c=losses(BASE,rotor_C=130)
        self.assertAlmostEqual(c["rotor_copper_W"]/b["rotor_copper_W"],365/310)
    def test_frequency_and_fan(self):
        h,w=specific_iron(1,50,.5,3.8,6.4)
        hh,ww=specific_iron(1,100,.5,3.8,6.4)
        self.assertAlmostEqual(hh,2*h)
        self.assertAlmostEqual(ww,4*w)
        self.assertAlmostEqual(losses(BASE,fan_W=5000)["known_loss_W"]-losses(BASE)["known_loss_W"],5000)
    def test_guards(self):
        with self.assertRaises(ValueError):
            losses(BASE,iron_method="both")
        c=copy.deepcopy(BASE);c["geometry"]["air_gap_mm"]=6
        with self.assertRaises(ValueError):
            losses(c)
if __name__=="__main__":
    unittest.main()
