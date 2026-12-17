"""CPS posts for 2026-12-18 (Friday), two business posts:
09:00 mobile patrol (human: guard driving a patrol vehicle, graded; route-strip format; also GBP) and
18:00 healthcare security (place: patrol truck at a healthcare building, graded + cropped; photo band + checklist card)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-18"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand", "photos") + "/"


def route(tik):
    stops = [("1", "Varied routes"), ("2", "Varied start points"), ("3", "Daily activity report")]
    if tik:
        rows = "".join(f'''<div style="display:flex;align-items:center;gap:22px;position:relative;z-index:1">
            <div data-qa="text" style="font-family:H;font-size:40px;width:68px;height:68px;flex:none;background:{RED};border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 8px {BLACK}">{n}</div>
            <div data-qa="text" style="font-weight:700;font-size:32px">{t}</div></div>''' for n, t in stops)
        return f'''<div style="position:relative;display:flex;flex-direction:column;gap:30px;margin:34px 0 40px">
            <div style="position:absolute;left:32px;top:30px;bottom:30px;border-left:4px dashed {RED}"></div>{rows}</div>'''
    cells = "".join(f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:14px;position:relative;z-index:1">
        <div data-qa="text" style="font-family:H;font-size:40px;width:68px;height:68px;background:{RED};border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 8px {CHAR}">{n}</div>
        <div data-qa="text" style="font-weight:700;font-size:26px;text-align:center;line-height:1.25">{t}</div></div>''' for n, t in stops)
    return f'''<div style="position:relative;display:flex;background:{CHAR};border:2px solid #2B2D33;border-radius:18px;padding:26px 10px 24px;margin:30px 0 34px">
        <div style="position:absolute;left:16%;right:16%;top:59px;border-top:4px dashed {RED}"></div>{cells}</div>'''


def patrol(size):
    tik = size == "tiktok"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Mobile patrol.<span class="a">No set routine.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Our officers change their routes and start<br>points, then report on every visit.</div>
    {route(tik)}''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.4) 9%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 34%, rgba(12,12,14,.9) 50%, {BLACK} 58%)"
        return S.page(size, "cps-guard-driving-windshield-graded.jpg", 1250, "50% 22%", fade, inner, top=60)
    fade = (f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 16%, rgba(12,12,14,0) 40%, rgba(12,12,14,.92) 60%, {BLACK} 68%),"
            f"linear-gradient(90deg, rgba(12,12,14,.0) 50%, rgba(12,12,14,.35))")
    return S.page(size, "cps-guard-driving-windshield-graded.jpg", 1000, "50% 26%", fade, inner)


def healthcare(size):
    tik = size == "tiktok"
    items = ["Trained in communication &amp; crisis response", "A plan built around your facility",
             "Daily activity reports", "24/7/365 dispatch centre"]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:{16 if tik else 13}px 0;{'' if i == 0 else 'border-top:2px solid #2B2D33'}">
        <div style="width:40px;height:40px;flex:none;border-radius:10px;background:{RED};display:flex;align-items:center;justify-content:center">
        <svg width="24" height="24" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
        <div data-qa="text" style="font-weight:600;font-size:27px;line-height:1.25">{t}</div></div>''' for i, t in enumerate(items))
    band_h = 470 if tik else 400
    band = f'''<div style="position:relative;height:{band_h}px;border-radius:22px;overflow:hidden;margin-top:{34 if tik else 28}px;flex:none;
        background:url(file://{PH}cps-truck-hospital-graded.jpg) {'100%' if tik else '66%'} 62% / {'auto 128%' if tik else '128% auto'} no-repeat"></div>'''
    card = f'''<div style="background:{CHAR};border:2px solid #2B2D33;border-radius:18px;padding:{12 if tik else 8}px 26px;margin:{-60 if tik else -54}px 26px 0;position:relative;z-index:3;box-shadow:0 18px 40px rgba(0,0,0,.5);flex:none">{rows}</div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <h1 data-qa="text" style="margin-top:{40 if tik else 30}px;font-size:{96 if tik else 92}px">Healthcare sites.<span class="a">Calm, steady guards.</span></h1>
    {band}{card}<div style="flex:1"></div>''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    return S.page(size, "cps-truck-hospital-graded.jpg", 0, "50% 50%", "none", inner)


POSTS = [("CPS_23_business_mobile_patrol", patrol), ("CPS_24_business_healthcare_security", healthcare)]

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
