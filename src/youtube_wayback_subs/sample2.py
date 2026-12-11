import json, csv, re, os
from concurrent.futures import ThreadPoolExecutor
from ytparse import *
from parse2 import *
NEW={"thechesswebsite":dict(id="UCHz5JQAUSkjxrosDIWCtEdw",urls=["youtube.com/user/thechesswebsite","youtube.com/c/thechesswebsite"]),
 "Samay Raina":dict(id="UCAov2BBv1ZJav0c_yHEciAw",urls=["youtube.com/c/SamayRainaOfficial","youtube.com/@SamayRainaOfficial"]),
 "ChessBase India":dict(id="UCIsEhwBMPkRHsEgqYAPQHsA",urls=["youtube.com/c/ChessBaseIndia","youtube.com/@ChessBaseIndia","youtube.com/user/ChessBaseIndia"])}
def targets(ts_sorted):
    buckets={}
    for t in ts_sorted:
        y,m=int(t[:4]),int(t[4:6])
        key=(y,m) if 2020<=y<=2022 else (y,(m-1)//3)
        d=abs(int(t[6:8])-15)+(0 if 2020<=y<=2022 else abs(((m-1)%3)-1)*30)
        if key not in buckets or d<buckets[key][0]: buckets[key]=(d,t)
    return [v[1] for k,v in sorted(buckets.items())]
jobs=[]
for ch,c in NEW.items():
    allts={}
    for u in ["youtube.com/channel/"+c["id"]]+c["urls"]:
        for t in cdx(u,limit=3000): allts[t]=u
    print(ch,len(allts),flush=True)
    for t in targets(sorted(allts)):
        if int(t[:4])>=2015: jobs.append((ch,t,allts[t]))
print(len(jobs),flush=True)
def work(j):
    ch,t,u=j
    h=fetch(t,"https://www."+u)
    if not h: return dict(channel=ch,ts=t,url_used=u,title="",raw="",subs="",layout="FETCHFAIL")
    raw,lay=own_subs(h); tt=re.search(r'<title>([^<]*)',h)
    return dict(channel=ch,ts=t,url_used=u,title=(tt.group(1).strip() if tt else ""),raw=raw or "",subs=norm(raw) if raw else "",layout=lay or "none")
new=not os.path.exists("samples2.csv")
f=open("samples2.csv","a",newline=""); w=csv.DictWriter(f,fieldnames=["channel","ts","url_used","title","raw","subs","layout"])
if new: w.writeheader()
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(work,jobs): w.writerow(r); f.flush()
print("DONE",flush=True)
