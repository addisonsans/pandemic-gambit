from ytparse import *
from parse2 import *
import json
cd=json.load(open("cdx.json"))
for ch,rng in [("agadmator",("20181201","20190131")),("ChessNetwork",("20181101","20190131")),("thechesswebsite",("20181101","20190131"))]:
    ks=sorted(k for k in cd[ch] if rng[0]<=k<=rng[1])
    seen=set()
    for k in ks:
        if k[:8] in seen: continue
        seen.add(k[:8])
        h=fetch(k,"https://www."+cd[ch][k])
        print(ch,k,cd[ch][k][-30:],own_subs(h) if h else None,flush=True)
