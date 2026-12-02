import copy
import unittest
from design_model import BASE, thermal
from magnetic_model import magnetic, field_strength, BH

class MagneticRegression(unittest.TestCase):
    def test_old_point(self):
        a=magnetic(BASE,B_gap=.88)
        self.assertAlmostEqual(a["carter"],1.20663265,places=7)
        self.assertAlmostEqual(a["flux_Wb"],.070380514,places=8)
        self.assertAlmostEqual(a["mmf_At"]["air_gap_pair"],8494.694,delta=.002)
        self.assertAlmostEqual(a["mmf_At"]["total_pair"],11169.09,delta=1)
        self.assertAlmostEqual(a["leakage_pct"],19.18,delta=.02)
        self.assertAlmostEqual(a["tooth_residual_T"],0,places=12)
    def test_rated_occ(self):
        a=magnetic(BASE)
        self.assertAlmostEqual(a["U_LL_V"],6300,places=6)
        self.assertAlmostEqual(a["B_gap_T"],.888528,places=6)
        self.assertAlmostEqual(a["mmf_At"]["total_pair"],11697.3,delta=1)
        self.assertAlmostEqual(a["field_current_no_load_A"],56.78146,delta=.01)
    def test_gap_change(self):
        c=copy.deepcopy(BASE)
        c["geometry"]["air_gap_mm"]=6
        a=magnetic(c)
        self.assertAlmostEqual(a["mmf_At"]["total_pair"],13241.64,delta=.02)
        self.assertGreater(a["leakage_Wb"],magnetic(BASE)["leakage_Wb"])
        with self.assertRaises(ValueError):
            thermal(c)
    def test_occ_monotonic(self):
        a=[magnetic(BASE,voltage=6300*i/20) for i in range(21)]
        self.assertAlmostEqual(a[0]["mmf_At"]["total_pair"],0,places=8)
        self.assertTrue(all(x["mmf_At"]["total_pair"]<y["mmf_At"]["total_pair"] for x,y in zip(a,a[1:])))
    def test_extended_data(self):
        self.assertAlmostEqual(field_strength(BH["lamination"],1.81),150)
        self.assertGreater(magnetic(BASE,voltage=6800,extended=True)["B_tooth_T"],1.75)
    def test_domains(self):
        with self.assertRaises(ValueError):
            field_strength(BH["lamination"],2.11)
        with self.assertRaises(ValueError):
            magnetic(BASE,voltage=6400)
        c=copy.deepcopy(BASE)
        c["geometry"]["pole_cover"]=.8
        with self.assertRaises(ValueError):
            magnetic(c)
if __name__=="__main__":
    unittest.main()
