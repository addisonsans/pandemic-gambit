import sys, asyncio
from playwright.sync_api import sync_playwright
def get(url, shot=None, wait=3000, full=False, w=1600, h=1000):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True, args=["--no-sandbox"])
        c = b.new_context(viewport={"width":w,"height":h}, user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36")
        pg = c.new_page()
        try:
            r = pg.goto(url, wait_until="domcontentloaded", timeout=45000)
            st = r.status if r else None
        except Exception as e:
            print("ERR", e); st=None
        pg.wait_for_timeout(wait)
        if shot: pg.screenshot(path=shot, full_page=full)
        title = pg.title(); txt = pg.inner_text("body")
        b.close()
        return st, title, txt
if __name__=="__main__":
    st,t,txt = get(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else None)
    print(st,t); print(txt[:3000])
