"""CPS posts for 2026-12-25 (Friday, Christmas Day), two business posts:
09:00 Christmas Day greeting + guard staffing ('duty roster' card with HANDLED stamps; woman guard at the CPS truck; also GBP)
18:00 New Year's Eve event security ('admission ticket' card with a DEC 31 stub; event-venue team)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-25"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")


def staffing(size):
    tik = size == "tiktok"
    rows_data = [("Recruiting", "Guards found for you"),
                 ("Supervision", "Managed by our team"),
                 ("Overtime", "Handled by us, not you")]
    rows = "".join(f'''<div style="display:flex;align-items:center;justify-content:space-between;gap:18px;padding:{16 if tik else 13}px 0;border-top:2px solid #2B2D33">
        <div><div data-qa="text" style="font-weight:700;font-size:{30 if tik else 28}px;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:{23 if tik else 21}px;color:{GREY};margin-top:3px;white-space:nowrap">{b}</div></div>
        <div data-qa="text" style="flex:none;border:3px solid {RED};color:{RED};font-weight:700;font-size:{19 if tik else 17}px;letter-spacing:2.5px;padding:7px 12px;border-radius:8px;transform:rotate(-6deg)">HANDLED</div></div>''' for a, b in rows_data)
    head = f'''<div style="display:flex;justify-content:space-between;align-items:baseline;padding-bottom:12px">
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px;color:{GREY};text-transform:uppercase">Duty roster</div>
        <div data-qa="text" style="font-family:H;font-size:30px;letter-spacing:1px;color:#fff">DEC 25</div></div>'''
    card = f'''<div style="background:rgba(23,24,28,.95);border:2px solid #2B2D33;border-left:6px solid {RED};border-radius:20px;padding:20px 26px {8 if tik else 6}px;box-shadow:0 26px 60px rgba(0,0,0,.6);{'' if tik else 'width:470px;'}">
      {head}{rows}</div>'''
    over = f'''<div data-qa="text" style="font-weight:700;font-size:24px;letter-spacing:4px;color:{RED};text-transform:uppercase;margin-bottom:14px;flex:none">December 25 · Christmas Day</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{108 if tik else 112}px">Merry Christmas.<span class="a">Shifts covered.</span></h1>'''
    if tik:
        sub = '''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Need guards in the new year?<br>We handle the staffing for you.</div>'''
        inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{over}{h}{sub}
        <div style="margin:28px 0 34px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 10%, rgba(12,12,14,0) 26%, rgba(12,12,14,.7) 44%, {BLACK} 54%)"
        return S.page(size, "cps-guard-truck-woman-logo.jpg", 1000, "40% 0%", fade, inner, top=150)
    # feed: photo on the LEFT 60%, roster card top-right, text along the bottom
    extra = f'''<style>body .photo {{ left: 0; width: 640px; }}
      body .photo::after {{ background: linear-gradient(270deg, {BLACK} 0%, rgba(12,12,14,0) 32%), linear-gradient(180deg, rgba(12,12,14,.35) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 52%, {BLACK} 86%); }}</style>'''
    sub = '''<div class="sub" data-qa="text" style="margin:22px 0 30px;font-size:30px">Need guards in the new year? We handle<br>recruiting, supervision and overtime.</div>'''
    inner = extra + S.header("FOR BUSINESSES") + f'''
    <div style="margin-top:56px;align-self:flex-end">{card}</div>
    <div style="flex:1"></div>{over}{h}{sub}''' + S.footer_quote()
    return S.page(size, "cps-guard-truck-woman-logo.jpg", 960, "40% 8%", "none", inner)


def nye(size):
    tik = size == "tiktok"
    rows_data = ["Licensed, insured &amp; bonded guards", "A plan built around your venue", "24/7/365 dispatch behind the team"]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:16px;margin-top:{16 if tik else 13}px">
        <div style="width:14px;height:14px;flex:none;background:{RED};transform:rotate(45deg)"></div>
        <div data-qa="text" style="font-weight:600;font-size:{27 if tik else 25}px;white-space:nowrap">{t}</div></div>''' for t in rows_data)
    main = f'''<div style="flex:1;padding:22px 28px 24px">
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px;color:{GREY};text-transform:uppercase">Admit · Event security</div>
        {rows}</div>'''
    stub = f'''<div style="flex:none;width:{170 if tik else 160}px;background:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center;border-left:3px dashed rgba(255,255,255,.55)">
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px">DEC</div>
        <div data-qa="text" style="font-family:H;font-size:{84 if tik else 78}px;line-height:1.5;width:100%;text-align:center;white-space:nowrap">31</div>
        <div data-qa="text" style="font-weight:700;font-size:17px;letter-spacing:3px;margin-top:2px">THURSDAY</div></div>'''
    card = f'''<div style="display:flex;background:rgba(23,24,28,.96);border:2px solid #2B2D33;border-radius:20px;overflow:hidden;box-shadow:0 26px 60px rgba(0,0,0,.6)">{main}{stub}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 106}px">New Year's Eve?<span class="a">Book event security.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:26px;font-size:30px">Hosting a party or a venue night? Our<br>event guards let you focus on your guests.</div>'''
    inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}{sub}
    <div style="margin:{30 if tik else 26}px 0 {34 if tik else 30}px">{card}</div>''' + S.footer_quote()
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.15) 10%, rgba(12,12,14,0) 24%, rgba(12,12,14,.6) 40%, {BLACK} 50%)"
        return S.page(size, "cps-team-event-venue.jpg", 880, "50% 30%", fade, inner, top=200)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 42%, {BLACK} 82%)"
    return S.page(size, "cps-team-event-venue.jpg", 760, "50% 20%", fade, inner)


POSTS = [("CPS_38_business_christmas_staffing", staffing),
         ("CPS_39_business_nye_event_security", nye)]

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
