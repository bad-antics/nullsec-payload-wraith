import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_wraith.core import MACRotator,StealthManager

class TestMAC(unittest.TestCase):
    def test_generate(self):
        m=MACRotator()
        mac=m.generate_random_mac()
        self.assertEqual(len(mac),17)
        self.assertEqual(mac.count(":"),5)
    def test_dry_run(self):
        m=MACRotator()
        r=m.change_mac("wlan0",dry_run=True)
        self.assertEqual(r["status"],"dry_run")

class TestStealth(unittest.TestCase):
    def test_mode(self):
        s=StealthManager()
        r=s.set_mode("passive")
        self.assertEqual(r["mode"],"passive")
    def test_score(self):
        s=StealthManager()
        r=s.get_stealth_score({"mac_rotation":True,"low_power":True,"passive_mode":True,"log_cleanup":True,"timing_randomization":True})
        self.assertEqual(r["rating"],"GHOST")

if __name__=="__main__": unittest.main()
