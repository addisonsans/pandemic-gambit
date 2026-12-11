import re
def norm(s):
    s=s.replace(",","").strip()
    m=re.match(r"([\d.]+)\s*([KMB]?)",s)
    if not m: return None
    v=float(m.group(1)); return int(v*{"":1,"K":1e3,"M":1e6,"B":1e9}[m.group(2)])
def own_subs(html):
    # returns (raw text, layout)
    # layout 1: c4TabbedHeaderRenderer
    i=html.find('"c4TabbedHeaderRenderer"')
    if i>=0:
        m=re.search(r'"subscriberCountText":\{(?:"accessibility":\{"accessibilityData":\{"label":"[^"]*"\}\},)?"simpleText":"([^"]+)"', html[i:i+30000])
        if m: return m.group(1),"c4"
    # layout 2: 2022+ pageHeader (metadata rows)
    for pat in [r'"pageHeaderViewModel".{0,6000}?"content":"([\d.,]+[KM]? subscribers)"',
                r'"metadataParts":\[\{"text":\{"content":"[^"]*"\}\},\{"text":\{"content":"([\d.,]+[KM]? subscribers)"',
                r'"subscriberCountText":\{"simpleText":"([\d.,]+[KM]? subscribers)"\}']:
        m=re.search(pat,html,re.S)
        if m:
            return m.group(1),"new"
    # layout 3: old html
    m=re.search(r'yt-subscription-button-subscriber-count-(?:un)?branded-horizontal[^>]*>([\d.,KM]+)<',html)
    if m: return m.group(1),"old"
    m=re.search(r'subscriber-count[^>]*title="([\d,]+)"',html)
    if m: return m.group(1),"old2"
    m=re.search(r'([\d.,]+[KM]?) subscribers?',html)
    if m: return m.group(0),"loose"
    return None,None
