import re, json, subprocess, sys, time
def fetch(ts, url, tries=3):
    for i in range(tries):
        r = subprocess.run(["curl","-s","--compressed","-m","90","-L",f"https://web.archive.org/web/{ts}id_/{url}"],capture_output=True)
        if r.returncode==0 and len(r.stdout)>5000: return r.stdout.decode("utf8","replace")
        time.sleep(2)
    return None
def cdx(url, frm=None, to=None, limit=2000, match=None):
    q=f"https://web.archive.org/cdx/search/cdx?url={url}&output=txt&fl=timestamp,statuscode&filter=statuscode:200&limit={limit}"
    if match: q+=f"&matchType={match}"
    if frm: q+=f"&from={frm}"
    if to: q+=f"&to={to}"
    r = subprocess.run(["curl","-s","-m","120",q],capture_output=True,text=True)
    return [l.split()[0] for l in r.stdout.strip().splitlines() if l.strip()]
def own_header(html):
    out={}
    m = re.search(r'"c4TabbedHeaderRenderer":\{"channelId":"(UC[\w-]{22})","title":"([^"]+)"', html)
    if m:
        out["id"],out["title"]=m.groups()
        seg = html[m.end():m.end()+6000]
        s = re.search(r'"subscriberCountText":\{"(?:accessibility":\{"accessibilityData":\{"label":"[^"]*"\}\},"simpleText|simpleText)":"([^"]+)"', seg)
        if s: out["subs"]=s.group(1)
        return out
    # new header
    m = re.search(r'"pageHeaderViewModel".{0,3000}?"content":"([\d.,KM]+ subscribers)"', html, re.S)
    if m: out["subs"]=m.group(1)
    t = re.search(r'<title>([^<]+)</title>', html)
    if t: out["title"]=t.group(1)
    mm = re.search(r'"externalId":"(UC[\w-]{22})"',html)
    if mm: out["id"]=mm.group(1)
    if "subs" not in out:
        m = re.search(r'([\d.,]+[KM]? subscribers)', html)
        if m: out["subs"]=m.group(1)
    return out
def related(html):
    return re.findall(r'"subscriberCountText":\{"simpleText":"([^"]+)"\},"navigationEndpoint":\{[^}]*?"browseId":"(UC[\w-]{22})".{0,400}?"title":\{"simpleText":"([^"]+)"', html, re.S)
