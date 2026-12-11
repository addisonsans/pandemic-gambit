import csv, re, datetime, collections, json
def load():
    rows=[]
    for f in ["samples.csv","samples2.csv","samples3.csv"]:
        try: rows+=list(csv.DictReader(open(f)))
        except FileNotFoundError: pass
    return rows
def parse(r):
    raw=(r["raw"] or "").strip(); lay=r["layout"]
    if lay in("FETCHFAIL","none") or not raw: return None
    s=raw.replace("\u00a0"," ")
    if lay in("old","old2") and re.match(r"^[\d,.]+$",s): return int(re.sub(r"[.,]","",s))
    m=re.match(r"^([\d.,]+)\s*(K|M)?(?:\s*subscribers?)?$",s)
    if m:
        v=float(m.group(1).replace(",","")); mult={None:1,"K":1e3,"M":1e6}[m.group(2)]; return int(round(v*mult))
    if lay in("old","old2") and re.match(r"^[\d,.]+$",s):
        return int(re.sub(r"[.,]","",s))
    m=re.match(r"^([\d]+),(\d+) Mio",s)
    if m: return int(round(float(m.group(1)+"."+m.group(2))*1e6))
    m=re.match(r"^(\d+)\.000 ",s)
    if m: return int(m.group(1))*1000
    m=re.match(r"^(\d+) ألف",s)
    if m: return int(m.group(1))*1000
    return None
def keep(ch,rs):
    # drop wrong-channel/junk points: Chess.com user/chess pages; values far below the running max
    out=[];mx=0
    for r in sorted(rs,key=lambda r:r["ts"]):
        v=r["subs"]
        if not v: continue
        if ch=="Chess.com" and "channel/UC5kS0l76kC0xOzMPtOmSFGw" not in r["url_used"] and r["date"]<"2020-07": continue
        if v<0.8*mx: r["flag"]="dropped: below 80% of earlier max"; continue
        mx=max(mx,v); out.append(r)
    return out
ALIASES={"Hikaru (GMHikaru)":"GMHikaru"}
def clean():
    rows=load(); out=[]
    for r in rows:
        v=parse(r)
        t=r["title"].lower()
        ch=ALIASES.get(r["channel"],r["channel"])
        out.append(dict(channel=ch,ts=r["ts"],date=datetime.datetime.strptime(r["ts"],"%Y%m%d%H%M%S").date().isoformat(),subs=v,raw=r["raw"],layout=r["layout"],url_used=r["url_used"],title=r["title"].replace("\n"," ")[:80]))
    return out
if __name__=="__main__":
    c=clean()
    by=collections.defaultdict(list)
    for r in c: by[r["channel"]].append(r)
    for ch,rs in by.items():
        rs.sort(key=lambda r:r["ts"]); print("==",ch,len(rs),"parsed",sum(1 for r in rs if r["subs"]))
        print(" ".join(f"{r['date'][:7]}:{r['subs']}" for r in rs if r["subs"]))
