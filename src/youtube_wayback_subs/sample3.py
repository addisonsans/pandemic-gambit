import json, csv, re, os
from concurrent.futures import ThreadPoolExecutor
from ytparse import *
from parse2 import *
from channels import CH
cd=json.load(open("cdx.json"))
NEW={"thechesswebsite":dict(id="UCHz5JQAUSkjxrosDIWCtEdw",urls=["youtube.com/user/thechesswebsite","youtube.com/c/thechesswebsite"]),
 "ChessBase India":dict(id="UCIsEhwBMPkRHsEgqYAPQHsA",urls=["youtube.com/c/ChessBaseIndia","youtube.com/@ChessBaseIndia","youtube.com/user/ChessBaseIndia"])}
pools={}
for ch in ["ChessNetwork","agadmator","Hikaru (GMHikaru)","Chess Talk","Chess.com"]: pools[ch]=cd[ch]
for ch,c in NEW.items():
    allts={}
    for u in ["youtube.com/channel/"+c["id"]]+c["urls"]:
        for t in cdx(u,limit=3000): allts[t]=u
    pools[ch]=allts
def targets(ts_sorted):
    b={}
    for t in ts_sorted:
        if not ("20170601"<=t[:8]<="20200229"): continue
        key=(int(t[:4]),int(t[4:6])); d=abs(int(t[6:8])-15)
        if key not in b or d<b[key][0]: b[key]=(d,t)
    return [v[1] for k,v in sorted(b.items())]
done=set()
for f in ["samples.csv","samples2.csv"]:
    for r in csv.DictReader(open(f)): done.add((r["channel"],r["ts"]))
jobs=[]
for ch,ts in pools.items():
    for t in targets(sorted(ts)):
        if (ch,t) not in done: jobs.append((ch,t,ts[t]))
print(len(jobs),flush=True)
def work(j):
    ch,t,u=j
    h=fetch(t,"https://www."+u)
    if not h: return dict(channel=ch,ts=t,url_used=u,title="",raw="",subs="",layout="FETCHFAIL")
    raw,lay=own_subs(h); tt=re.search(r'<title>([^<]*)',h)
    return dict(channel=ch,ts=t,url_used=u,title=(tt.group(1).strip() if tt else ""),raw=raw or "",subs=norm(raw) if raw else "",layout=lay or "none")
new=not os.path.exists("samples3.csv")
f=open("samples3.csv","a",newline=""); w=csv.DictWriter(f,fieldnames=["channel","ts","url_used","title","raw","subs","layout"])
if new: w.writeheader()
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(work,jobs): w.writerow(r); f.flush()
print("DONE",flush=True)
