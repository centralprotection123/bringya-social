"""CPS posts for 2026-12-17 (Thursday), two business posts:
09:00 alarm response (place: real CPS supervisor SUV in winter, photo-led + 3 chips; also GBP) and
18:00 event security, holiday event season (human: real CPS team line-up, photo-led + 3 chips)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-17"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def chips(items, tik):
    c = "".join(f'<div class="chip"><span class="dot"></span><div data-qa="text">{t}</div></div>' for t in items)
    return f'<div style="display:flex;flex-direction:column;align-items:flex-start;gap:14px;margin:{34 if tik else 28}px 0 {40 if tik else 34}px">{c}</div>'


def alarm(size):
    tik = size == "tiktok"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Alarm after hours?<span class="a">We'll respond.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">24-hour alarm response for your business,<br>backed by our 24/7/365 dispatch centre.</div>
    {chips(["24-hour alarm response", "24/7/365 dispatch centre", "Alarm systems from the same team"], tik)}
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.45) 8%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 32%, rgba(12,12,14,.92) 58%, {BLACK} 68%)"
        return S.page(size, "cps-patrol-suv-winter.jpg", 1060, "38% 50%", fade, inner, top=170)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.6) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 34%, rgba(12,12,14,.92) 62%, {BLACK} 74%)"
    return S.page(size, "cps-patrol-suv-winter.jpg", 820, "40% 50%", fade, inner)


def events(size):
    tik = size == "tiktok"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Hosting an event?<span class="a">Add event security.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Licensed event security guards for holiday<br>parties, gatherings and venues.</div>
    {chips(["Licensed, insured &amp; bonded", "A plan built around your venue", "24/7/365 dispatch behind every shift"], tik)}
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.45) 8%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 44%, rgba(12,12,14,.92) 62%, {BLACK} 72%)"
        return S.page(size, "cps-team-truck-garage.jpg", 1100, "50% 40%", fade, inner, top=140)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.6) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 44%, rgba(12,12,14,.9) 62%, {BLACK} 74%)"
    return S.page(size, "cps-team-truck-garage.jpg", 900, "50% 30%", fade, inner)


POSTS = [("CPS_21_business_alarm_response", alarm), ("CPS_22_business_event_security", events)]

if __name__ == "__main__":
    report = {}
    tmp = os.environ.get("TMPD", "/tmp")
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"{tmp}/{name}_{size}.html"
                open(html, "w").write(fn(size))
                pg.goto("file://" + html)
                pg.wait_for_timeout(500)
                report[f"{name}_{size}"] = pg.evaluate(S.QA_JS, size == "tiktok")
                png = OUT + f"{name}_{size}_{w}x{h}.png"
                pg.screenshot(path=png)
                Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92)
                os.remove(png)
                pg.close()
        b.close()
    print(json.dumps(report, indent=1))
