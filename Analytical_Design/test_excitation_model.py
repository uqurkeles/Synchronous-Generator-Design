import copy
import unittest
from design_model import BASE
from magnetic_model import magnetic
from excitation_model import loaded,no_load_voltage_for_mmf

class ExcitationRegression(unittest.TestCase):
    def test_nominal(self):
        a=loaded(BASE)
        for k,v in {"ED_phase_V":3970.95953,"psi_deg":59.058775,"armature_d_At":8992.555,
                    "field_mmf_At":26164.694,"field_current_A":127.013}.items():
            self.assertAlmostEqual(a[k],v,delta=.2 if k=="field_mmf_At" else .005,msg=k)
        self.assertAlmostEqual(a["loaded_leakage_Wb"],.02874152,places=6)
        self.assertAlmostEqual(a["field_winding"]["R75_ohm"],1.924618,places=6)
        self.assertAlmostEqual(a["field_winding"]["copper_loss_W"]/1000,31.049,delta=.002)
    def test_voltage_cases(self):
        for v,expected in [(5985,24290.40),(6615,29667.58)]:
            self.assertAlmostEqual(loaded(BASE,voltage=v)["field_mmf_At"],expected,delta=.3)
        self.assertAlmostEqual(loaded(BASE,voltage=6615)["field_margin_A"],151.22,delta=.01)
    def test_leading_and_zero(self):
        self.assertAlmostEqual(loaded(BASE,leading=True)["field_mmf_At"],8739.25,delta=.1)
        self.assertAlmostEqual(loaded(BASE,load=0)["field_current_A"],magnetic(BASE)["field_current_no_load_A"],places=8)
    def test_regulation(self):
        v=no_load_voltage_for_mmf(BASE,loaded(BASE)["field_mmf_At"])
        self.assertAlmostEqual(v,7668.73,delta=2)
    def test_guards(self):
        with self.assertRaises(ValueError):
            magnetic(BASE,voltage=6400)
        with self.assertRaises(ValueError):
            loaded(BASE,load=1.2)
        c=copy.deepcopy(BASE);c["geometry"]["air_gap_mm"]=6
        with self.assertRaises(ValueError):
            loaded(c)
if __name__=="__main__":
    unittest.main()
