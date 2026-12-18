"""CPS posts for 2026-12-19 (Saturday), two business posts:
09:00 retail & loss prevention (holiday shopping weekend; circular portrait cut-out of a CPS guard in a mall + checklist; also GBP) and
18:00 truck yards (full-bleed night truck-yard photo + 'night log' card)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-19"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand", "photos") + "/"

TICK = '''<svg width="24" height="24" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'''


def retail(size):
    tik = size == "tiktok"
    items = ["Retail &amp; loss prevention guards", "Store and mall coverage", "A plan from a 5-step risk assessment"]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:16px">
        <div style="width:40px;height:40px;flex:none;border-radius:10px;background:{RED};display:flex;align-items:center;justify-content:center">{TICK}</div>
        <div data-qa="text" style="font-weight:600;font-size:{29 if tik else 27}px;line-height:1.25">{t}</div></div>''' for t in items)
    d = 470 if tik else 470
    circle = f'''<div style="width:{d}px;height:{d}px;flex:none;border-radius:50%;border:8px solid {RED};box-shadow:0 0 0 10px {BLACK},0 0 0 12px #2B2D33,0 24px 50px rgba(0,0,0,.6);
        background:url(file://{PH}cps-guard-mall-portrait-woman.jpg) 50% 9% / 150% auto no-repeat"></div>'''
    if tik:
        mid = f'''<div style="display:flex;justify-content:center;margin:34px 0 0">{circle}</div>
        <div style="display:flex;flex-direction:column;gap:22px;margin-top:38px">{rows}</div>'''
    else:
        mid = f'''<div style="display:flex;align-items:center;gap:40px;margin-top:52px">{circle}
        <div style="display:flex;flex-direction:column;gap:26px;flex:1;min-width:0">{rows}</div></div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <h1 data-qa="text" style="margin-top:{36 if tik else 34}px;font-size:{98 if tik else 100}px">Holiday rush?<span class="a">Guard the floor.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px;font-size:{30 if tik else 29}px">Uniformed retail security for the busiest<br>shopping weeks of the year.</div>
    {mid}<div style="flex:1"></div>''' + S.footer_quote()
    # soft red glow + faint mall photo texture behind (graded, very dark)
    return S.page(size, "cps-guard-mall-portrait-woman.jpg", 0, "50% 50%", "none", inner).replace(
        "<body ", f'''<body data-x="1" ''').replace(
        '<div class="photo"></div>',
        f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at {'50% 46%' if tik else '28% 62%'}, rgba(211,20,27,.22), rgba(12,12,14,0) 45%)"></div>''')


def yard(size):
    tik = size == "tiktok"
    rows = [("Gate &amp; perimeter", "Checked"), ("Trailers &amp; lot", "Checked"), ("Daily activity report", "Sent")]
    body = "".join(f'''<div style="display:flex;align-items:center;justify-content:space-between;padding:11px 0;{'' if i == 0 else 'border-top:2px dashed #34363D'}">
        <div style="display:flex;align-items:center;gap:16px"><div class="dot"></div><div data-qa="text" style="font-weight:600;font-size:{29 if tik else 27}px">{a}</div></div>
        <div data-qa="text" style="font-weight:700;font-size:21px;letter-spacing:2px;text-transform:uppercase;color:{RED};border:2px solid {RED};border-radius:8px;padding:5px 12px">{b}</div></div>'''
                   for i, (a, b) in enumerate(rows))
    card = f'''<div style="background:rgba(23,24,28,.95);border:2px solid #2B2D33;border-radius:18px;padding:14px 28px 8px;box-shadow:0 18px 40px rgba(0,0,0,.5);flex:none;margin:0 0 {36 if tik else 30}px">
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px;color:{GREY};text-transform:uppercase;padding-bottom:4px">Licensed truck yard guards · night log</div>{body}</div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <h1 data-qa="text" style="margin-top:{40 if tik else 34}px;font-size:{100 if tik else 104}px">Truck yards.<span class="a">Watched after dark.</span></h1>
    <div style="flex:1"></div>{card}''' + S.footer_quote()
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.6) 12%, rgba(12,12,14,.45) 36%, rgba(12,12,14,0) 50%, rgba(12,12,14,0) 82%, {BLACK} 96%)"
        return S.page(size, "cps-truck-yard-night.jpg", 1150, "41% 50%", fade, inner, top=200)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.7) 0%, rgba(12,12,14,.5) 33%, rgba(12,12,14,0) 46%, rgba(12,12,14,0) 80%, {BLACK} 95%)"
    return S.page(size, "cps-truck-yard-night.jpg", 1000, "45% 50%", fade, inner)


POSTS = [("CPS_25_business_retail_holiday", retail), ("CPS_26_business_truck_yards", yard)]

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
