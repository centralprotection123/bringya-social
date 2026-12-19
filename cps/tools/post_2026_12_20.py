"""CPS posts for 2026-12-20 (Sunday), two business posts:
09:00 CCTV rental + mobile surveillance units for construction sites over the holiday shutdown
      (half photo + panel: patrol car at a construction site, 'shutdown week' calendar strip; also GBP) and
18:00 hotel security over the busy holiday weeks (portrait of a CPS guard with radio in a parkade + 'key card' checklist)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image, ImageEnhance

DAY = "2026-12-20"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
PH = os.path.join(HERE, "..", "brand", "photos") + "/"
TMP = os.environ.get("TMPD", "/tmp")

# winter grade: pull the warm dry-grass / blue sky saturation down a bit
_g = f"{TMP}/cps-patrol-car-construction-winter.jpg"
im = Image.open(PH + "cps-patrol-car-construction.jpg").convert("RGB")
im = ImageEnhance.Color(im).enhance(0.55)
im = ImageEnhance.Brightness(im).enhance(0.92)
im.save(_g, quality=94)


def cameras(size):
    tik = size == "tiktok"
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    tiles = "".join(f'''<div style="flex:1;background:{CHAR};border:2px solid #2B2D33;border-radius:12px;padding:12px 0 14px;display:flex;flex-direction:column;align-items:center;gap:10px">
        <div data-qa="text" style="font-weight:700;font-size:{20 if tik else 19}px;letter-spacing:1.5px;color:{GREY}">{d}</div>
        <div style="width:22px;height:22px;border-radius:50%;background:{RED};box-shadow:0 0 14px rgba(211,20,27,.8)"></div>
        <div data-qa="text" style="font-weight:700;font-size:{20 if tik else 19}px;letter-spacing:1px">ON</div></div>''' for d in days)
    cal = f'''<div style="flex:none;margin-top:{34 if tik else 28}px">
      <div data-qa="text" style="font-weight:700;font-size:21px;letter-spacing:3px;text-transform:uppercase;color:{GREY};margin-bottom:12px">Holiday shutdown · cameras every day</div>
      <div style="display:flex;gap:{10 if tik else 12}px">{tiles}</div></div>'''
    chips = "".join(f'<div class="chip" style="flex:none;padding:15px 18px"><span class="dot"></span><div data-qa="text" style="font-size:{26 if tik else 25}px">{t}</div></div>'
                    for t in ["CCTV rental", "Solar-powered units", "Diesel generator backup"])
    wrap = "flex-direction:column;align-items:flex-start;gap:12px" if tik else "flex-wrap:wrap;gap:12px"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text" style="font-size:{104 if tik else 108}px">Crews off?<span class="a">Cameras on.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:26px;font-size:{30 if tik else 29}px">Mobile surveillance units and CCTV rental<br>for construction sites over the holidays.</div>
    {cal}
    <div style="display:flex;{wrap};margin:{28 if tik else 24}px 0 {36 if tik else 30}px">{chips}</div>''' + S.footer_quote()
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.2) 16%, rgba(12,12,14,0) 30%, rgba(12,12,14,0) 72%, {BLACK} 99%)"
        html = S.page(size, "x.jpg", 600, "40% 62%", fade, inner, top=110)
    else:
        fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 22%, rgba(12,12,14,0) 52%, {BLACK} 97%)"
        html = S.page(size, "x.jpg", 640, "40% 55%", fade, inner)
    return html.replace(f"url(file://{S.BK}photos/x.jpg)", f"url(file://{_g})")


KEY = '''<svg width="30" height="30" viewBox="0 0 24 24"><circle cx="8" cy="12" r="4.2" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M12 12h9M18 12v3.5M21 12v2.5" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg>'''


def hotel(size):
    tik = size == "tiktok"
    items = ["Licensed, insured &amp; bonded guards", "A daily activity report every shift", "24/7/365 dispatch behind your team"]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:16px;padding:{14 if tik else 12}px 0;{'' if i == 0 else 'border-top:2px solid #2B2D33'}">
        <div class="dot"></div><div data-qa="text" style="font-weight:600;font-size:{28 if tik else 26}px;line-height:1.25">{t}</div></div>''' for i, t in enumerate(items))
    card = f'''<div style="flex:none;background:linear-gradient(135deg,#1E1F25,#131418);border:2px solid #34363D;border-radius:26px;padding:24px 30px 14px;box-shadow:0 24px 50px rgba(0,0,0,.55);position:relative;overflow:hidden">
        <div style="position:absolute;right:-40px;top:-40px;width:180px;height:180px;border-radius:50%;background:rgba(211,20,27,.18)"></div>
        <div style="display:flex;align-items:center;gap:14px;margin-bottom:6px">
          <div style="width:52px;height:52px;border-radius:12px;background:{RED};display:flex;align-items:center;justify-content:center">{KEY}</div>
          <div data-qa="text" style="font-weight:700;font-size:21px;letter-spacing:3px;text-transform:uppercase;color:{GREY}">Hotel security · what you get</div></div>
        {rows}</div>'''
    if tik:
        inner = S.header("FOR BUSINESSES") + f'''
        <div style="flex:1"></div>
        <h1 data-qa="text" style="font-size:102px">Full house?<span class="a">Hotel security.</span></h1>
        <div class="sub" data-qa="text" style="margin-top:26px;font-size:30px">Uniformed guards for lobbies, floors and<br>parking through the busy holiday weeks.</div>
        <div style="margin:30px 0 36px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.2) 12%, rgba(12,12,14,0) 26%, rgba(12,12,14,.1) 40%, {BLACK} 62%)"
        return S.page(size, "cps-guard-woman-radio-garage.jpg", 1150, "50% 14%", fade, inner, top=150)
    # feed: photo panel on the right half, text on the left
    inner = S.header("FOR BUSINESSES") + f'''
    <h1 data-qa="text" style="margin-top:56px;font-size:104px">Full house?<span class="a">Hotel<br>security.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px;font-size:29px;max-width:560px">Uniformed guards for lobbies, floors and parking through the busy holiday weeks.</div>
    <div style="flex:1"></div>
    <div style="margin:0 0 30px">{card}</div>''' + S.footer_quote()
    html = S.page(size, "cps-guard-woman-radio-garage.jpg", 1000, "50% 10%", "none", inner)
    return html.replace("left: 0; right: 0; top: 0; background-size: cover;",
                        "left: 470px; right: 0; top: 0; background-size: cover;").replace(
        '<div class="photo"></div>',
        f'''<div class="photo"></div><div style="position:absolute;left:470px;top:0;width:610px;height:1000px;z-index:1;
        background:linear-gradient(90deg,{BLACK} 0%,rgba(12,12,14,.35) 22%,rgba(12,12,14,0) 45%),linear-gradient(180deg,rgba(12,12,14,0) 55%,{BLACK} 98%)"></div>''')


POSTS = [("CPS_27_business_holiday_shutdown_cameras", cameras), ("CPS_28_business_hotel_security", hotel)]

if __name__ == "__main__":
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"{TMP}/{name}_{size}.html"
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
