import copy
import unittest
from design_model import BASE
from electrical_model import electrical

class ElectricalRegression(unittest.TestCase):
    def test_steady(self):
        a=electrical(BASE)
        for k,v in {"R20_ohm":.142968,"Rdc_ohm":.173804235,
                    "X_slot_equivalent_ohm":1.67708,"X_tooth_tip_ohm":.09634785,
                    "X_end_ohm":1.01740792,"X_leakage_ohm":2.790835,
                    "Xah_ohm":21.26784,"Xd_ohm":21.099183,"Xq_ohm":11.29114}.items():
            self.assertAlmostEqual(a[k],v,delta=.0001,msg=k)
        self.assertAlmostEqual(a["stator_dc_loss_W"],30751.832,delta=.1)
    def test_layer_model(self):
        a=electrical(BASE,slot_model="layers")
        self.assertAlmostEqual(a["X_leakage_ohm"],2.77124,delta=.00005)
        self.assertLess(a["Xd_ohm"],electrical(BASE)["Xd_ohm"])
    def test_transient_H(self):
        t=electrical(BASE)["transient"]
        for k,v in {"Xd_prime_ohm":5.0138714,"Xd_double_prime_ohm":3.367374,
                    "Xq_double_prime_ohm":3.503952,"X2_ohm":3.435663,
                    "R_field_75_ohm":1.924618,"Td0_prime_s":2.19222,
                    "Td_prime_s":.520944,"Ta_s":.062922}.items():
            self.assertAlmostEqual(t[k],v,delta=.001,msg=k)
        self.assertIsNone(t["Td_double_prime_s"])
        self.assertGreater(t["Td0_prime_s"],t["Td_prime_s"])
    def test_temperature(self):
        a=electrical(BASE,130)
        self.assertGreater(a["Rdc_ohm"],electrical(BASE)["Rdc_ohm"])
        self.assertAlmostEqual(a["transient"]["Td_prime_s"],.442446,delta=.001)
    def test_gap_guard(self):
        cfg=copy.deepcopy(BASE);cfg["geometry"]["air_gap_mm"]=6
        self.assertLess(electrical(cfg,transient=False)["Xd_ohm"],electrical(BASE)["Xd_ohm"])
        with self.assertRaises(ValueError):
            electrical(cfg)
if __name__=="__main__":
    unittest.main()
