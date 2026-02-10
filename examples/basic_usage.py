from nullsec_payload_wraith.core import MACRotator,StealthManager
m=MACRotator()
for _ in range(5): print(f"Generated MAC: {m.generate_random_mac()}")
s=StealthManager()
for mode in ["passive","low_power","mac_rotate"]: print(f"Mode: {s.set_mode(mode)}")
print(f"\nStealth: {s.get_stealth_score({'mac_rotation':True,'passive_mode':True})}")
