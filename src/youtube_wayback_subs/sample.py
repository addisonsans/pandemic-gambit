import json, csv, re, sys, datetime, os
from concurrent.futures import ThreadPoolExecutor
from ytparse import *
from parse2 import *
from channels import CH
cd = json.load(open("cdx.json"))
extra=["Chess Talk","Rey Enigma","GMBenjaminFinegold"]
for n in extra:
    c=CH[n]; allts={}
    for u in ["youtube.com/channel/"+c["id"]]+c["urls"]:
        for t in cdx(u,limit=3000): allts[t]=u
    cd[n]=allts; print(n,len(allts),flush=True)
json.dump(cd,open("cdx.json","w"))
def targets(ts_sorted):
    # monthly for 2020-03..2022-12, quarterly else; one per bucket, closest to the 15th
    buckets={}
    for t in ts_sorted:
        y,m=int(t[:4]),int(t[4:6])
        if 2020<=y<=2022 : key=(y,m)
        else: key=(y,(m-1)//3)
        d=abs(int(t[6:8])-15) + (0 if 2020<=y<=2022 else abs(((m-1)%3)-1)*30)
        if key not in buckets or d<buckets[key][0]: buckets[key]=(d,t)
    return [v[1] for k,v in sorted(buckets.items())]
jobs=[]
for ch,ts in cd.items():
    if ch not in CH: continue
    for t in targets(sorted(ts)): jobs.append((ch,t,ts[t]))
print(len(jobs),"jobs",flush=True)
done=set()
if os.path.exists("samples.csv"):
    for r in csv.DictReader(open("samples.csv")): done.add((r["channel"],r["ts"]))
jobs=[j for j in jobs if (j[0],j[1]) not in done]
def work(j):
    ch,t,u=j
    url="https://www."+u
    h=fetch(t,url)
    if not h: return dict(channel=ch,ts=t,url_used=u,title="",raw="",subs="",layout="FETCHFAIL")
    raw,lay=own_subs(h)
    tt=re.search(r'<title>([^<]*)',h)
    return dict(channel=ch,ts=t,url_used=u,title=(tt.group(1).strip() if tt else ""),raw=raw or "",subs=norm(raw) if raw else "",layout=lay or "none")
new=not os.path.exists("samples.csv")
f=open("samples.csv","a",newline=""); w=csv.DictWriter(f,fieldnames=["channel","ts","url_used","title","raw","subs","layout"])
if new: w.writeheader()
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(work,jobs):
        w.writerow(r); f.flush()
print("DONE",flush=True)
