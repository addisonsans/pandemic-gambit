import re, json, sys
from playwright.sync_api import sync_playwright
handles = sys.argv[1:]
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True, args=["--no-sandbox"])
    c = b.new_context(viewport={"width":1600,"height":1000}, user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36")
    for h in handles:
        pg = c.new_page()
        try:
            r = pg.goto(f"https://socialblade.com/youtube/handle/{h}", wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(2500)
            html = pg.content(); txt = pg.inner_text("body")
            ids = set(re.findall(r"UC[\w-]{22}", html))
            m = re.search(r"\n([^\n]+)\n@[^\n]+\nView on YouTube\n\nSubscribers\n\n([^\n]+)\n\nViews\n\n([^\n]+)\n\nVideos\n\n([^\n]+)\n\nCreated On\n\n([^\n]+)", txt)
            out[h] = dict(status=r.status, title=pg.title(), ids=sorted(ids), m=m.groups() if m else None)
        except Exception as e:
            out[h] = dict(err=str(e)[:100])
        print(h, out[h], flush=True)
        pg.close()
    b.close()
json.dump(out, open("live_handles.json","w"), indent=1)
