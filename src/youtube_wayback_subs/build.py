import csv, datetime, collections
from analyze import clean, keep
D=datetime.date.fromisoformat
rows=clean()
by=collections.defaultdict(list)
for r in rows: by[r["channel"]].append(r)
kept={ch:keep(ch,rs) for ch,rs in by.items()}
# write cleaned csv
out=[]
for ch,rs in by.items():
    kset={r["ts"] for r in kept[ch]}
    for r in sorted(rs,key=lambda r:r["ts"]):
        status="kept" if r["ts"] in kset else ("unparsed" if not r["subs"] else r.get("flag","dropped"))
        out.append(dict(channel=ch,snapshot_utc=r["ts"],snapshot_date=r["date"],archive_url=f"https://web.archive.org/web/{r['ts']}/https://www.{r['url_used']}",raw_text=r["raw"],subscribers=r["subs"] or "",status=status))
out.sort(key=lambda r:(r["channel"],r["snapshot_utc"]))
with open("wayback_channel_subs.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out),"rows;",sum(1 for r in out if r["status"]=="kept"),"kept")
KEY=[("2017-09-15",None),("2018-12-15",None),("2019-12-15",None),("2020-06-15",None),("2020-12-15",None),("2021-02-07",None),("2021-06-15",None),("2021-09-18",None),("2022-12-15",None),("2023-12-15",None),("2024-05-16",None)]
def near(ch,date,win=60):
    best=None
    for r in kept.get(ch,[]):
        d=abs((D(r["date"])-D(date)).days)
        if d<=win and (best is None or d<best[0]): best=(d,r)
    return best
res=[]
for date,_ in KEY:
    row=[]
    for ch in kept:
        b=near(ch,date)
        if b: row.append((kept[ch] and b[1]["subs"],ch,b[1]["date"]))
    row.sort(reverse=True)
    res.append((date,row))
    print(date," | ".join(f"{ch} {s:,} ({d})" for s,ch,d in row[:6]))
import json; json.dump(res,open("keydates.json","w"))
