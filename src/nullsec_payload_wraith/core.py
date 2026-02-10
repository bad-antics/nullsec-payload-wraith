"""Wraith Stealth Operations"""
import random,subprocess,json,time,os

class MACRotator:
    OUI_PREFIXES=["00:50:56","00:0C:29","3C:22:FB","DC:A6:32","B8:27:EB","00:1A:A0"]
    
    def generate_random_mac(self):
        oui=random.choice(self.OUI_PREFIXES)
        nic=":".join(f"{random.randint(0,255):02x}" for _ in range(3))
        return f"{oui}:{nic}"
    
    def change_mac(self,interface,new_mac=None,dry_run=True):
        if new_mac is None: new_mac=self.generate_random_mac()
        if dry_run: return {"interface":interface,"new_mac":new_mac,"status":"dry_run"}
        try:
            subprocess.run(["ip","link","set",interface,"down"],check=True)
            subprocess.run(["ip","link","set",interface,"address",new_mac],check=True)
            subprocess.run(["ip","link","set",interface,"up"],check=True)
            return {"interface":interface,"new_mac":new_mac,"status":"changed"}
        except: return {"interface":interface,"error":"Failed to change MAC"}

class StealthManager:
    def __init__(self):
        self.mode="passive"
    
    def set_mode(self,mode):
        modes={"passive":"Monitor only, no transmit","low_power":"Reduced TX power",
               "mac_rotate":"Periodic MAC address rotation","channel_hop":"Random channel hopping"}
        if mode in modes:
            self.mode=mode
            return {"mode":mode,"description":modes[mode]}
        return {"error":"Invalid mode"}
    
    def reduce_tx_power(self,interface,power_dbm=1,dry_run=True):
        if dry_run: return {"interface":interface,"power":power_dbm,"status":"dry_run"}
        try:
            subprocess.run(["iwconfig",interface,"txpower",f"{power_dbm}dBm"],check=True)
            return {"interface":interface,"power":power_dbm,"status":"set"}
        except: return {"error":"Failed to set TX power"}
    
    def get_stealth_score(self,config):
        score=0
        if config.get("mac_rotation"): score+=25
        if config.get("low_power"): score+=20
        if config.get("passive_mode"): score+=25
        if config.get("log_cleanup"): score+=15
        if config.get("timing_randomization"): score+=15
        return {"stealth_score":score,"rating":"GHOST" if score>=80 else "COVERT" if score>=50 else "VISIBLE"}
