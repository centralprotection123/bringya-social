"""CPS posts for 2026-12-22 (Tuesday), two business posts:
09:00 24/7/365 dispatch over the holidays (white 'dispatch hours' door sign beside a guard at a patrol truck; also GBP)
18:00 large industrial / remote sites: layered security (four layers on a vertical line; patrol SUV at a solar farm)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-22"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")


def dispatch(size):
    tik = size == "tiktok"
    days = ["Christmas Eve", "Christmas Day", "Boxing Day", "New Year's Eve", "New Year's Day"]
    pad = 9 if tik else 17
    rows = "".join(f'''<div style="display:flex;justify-content:space-between;align-items:center;padding:{pad}px 0;border-top:2px solid #E3E5E9">
        <div data-qa="text" style="font-weight:600;font-size:{29 if tik else 27}px;color:{BLACK}">{d}</div>
        <div data-qa="text" style="font-weight:700;font-size:{29 if tik else 27}px;color:{RED}">24 hours</div></div>''' for d in days)
    sign = f'''<div style="background:#fff;border-radius:22px;padding:0 {30 if tik else 28}px {10 if tik else 12}px;overflow:hidden;box-shadow:0 26px 60px rgba(0,0,0,.6);{'' if tik else 'width:452px;'}">
      <div style="background:{RED};margin:0 -30px;padding:{14 if tik else 20}px 30px;display:flex;justify-content:center">
        <div data-qa="text" style="font-weight:700;font-size:{26 if tik else 27}px;letter-spacing:3px;text-transform:uppercase">Dispatch hours</div></div>{rows}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{108 if tik else 124}px">Holiday hours?<span class="a">Still 24/7/365.</span></h1>'''
    if tik:
        inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}
        <div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Our dispatch centre stays open right<br>through the holidays.</div>
        <div style="margin:28px 0 34px">{sign}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 12%, rgba(12,12,14,0) 30%, rgba(12,12,14,.55) 46%, {BLACK} 58%)"
        return S.page(size, "cps-guard-vehicle-door.jpg", 1300, "50% 0%", fade, inner, top=170)
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="display:flex;justify-content:flex-end;margin-top:14px">{sign}</div>
    <div style="flex:1"></div>{h}
    <div class="sub" data-qa="text" style="margin:26px 0 34px;font-size:31px">Our dispatch centre stays open right through the holidays,<br>behind every guard, patrol and alarm.</div>''' + S.footer_quote()
    html = S.page(size, "cps-guard-vehicle-door.jpg", 960, "50% 0%", "none", inner)
    return html.replace("left: 0; right: 0; top: 0; background-size: cover;",
                        "left: 0; right: 440px; top: 0; background-size: cover;").replace(
        '<div class="photo"></div>',
        f'''<div class="photo"></div><div style="position:absolute;left:0;top:0;width:640px;height:960px;z-index:1;
        background:linear-gradient(90deg,rgba(12,12,14,0) 66%,{BLACK} 100%),linear-gradient(180deg,rgba(12,12,14,0) 58%,{BLACK} 88%)"></div>''')


def layers(size):
    tik = size == "tiktok"
    items = [("In the air", "Drone surveillance"), ("On camera", "Mobile surveillance units"),
             ("On the road", "Mobile patrol"), ("On the ground", "Licensed guards")]
    rh = 84 if tik else 72
    rows = "".join(f'''<div style="display:flex;align-items:center;height:{rh}px;position:relative">
        <div style="width:40px;flex:none;display:flex;justify-content:center;z-index:1"><div style="width:24px;height:24px;background:{RED};transform:rotate(45deg);border:4px solid {BLACK};outline:2px solid {RED}"></div></div>
        <div style="flex:1;margin-left:22px;display:flex;align-items:center;height:{rh - 12}px;background:{CHAR};border:2px solid #2B2D33;border-radius:14px;padding:0 24px">
          <div data-qa="text" style="width:{246 if tik else 262}px;flex:none;white-space:nowrap;font-weight:700;font-size:{23 if tik else 24}px;letter-spacing:2px;text-transform:uppercase;color:{GREY}">{a}</div>
          <div data-qa="text" style="font-weight:700;font-size:{31 if tik else 32}px;white-space:nowrap">{b}</div></div></div>''' for a, b in items)
    stack = f'''<div style="position:relative;margin:{30 if tik else 24}px 0 {34 if tik else 26}px"><div style="position:absolute;left:18px;top:{rh // 2}px;bottom:{rh // 2}px;width:4px;background:#3A3C43"></div>{rows}</div>'''
    inner = S.header("INDUSTRIAL SITES") + f'''<div style="flex:1"></div>
    <h1 data-qa="text" style="font-size:{98 if tik else 106}px">Big site?<span class="a">Layer your security.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px;font-size:{30 if tik else 30}px">One partner for plants, warehouses{'<br>' if tik else ' '}and remote sites.</div>
    {stack}''' + S.footer_quote()
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.25) 22%, rgba(12,12,14,0) 45%, rgba(12,12,14,0) 86%, {BLACK} 100%)"
        return S.page(size, "cps-patrol-suv-solar-farm.jpg", 690, "82% 50%", fade, inner, top=95)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.45) 0%, rgba(12,12,14,0) 30%, rgba(12,12,14,0) 84%, {BLACK} 100%)"
    return S.page(size, "cps-patrol-suv-solar-farm.jpg", 632, "50% 50%", fade, inner, top=-50)


POSTS = [("CPS_32_business_dispatch_holiday_hours", dispatch),
         ("CPS_33_business_industrial_layered_security", layers)]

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
