"""CPS posts for 2026-12-23 (Wednesday), two business posts:
09:00 condo security over the holidays (white 'holiday coverage' notice card over a guard outside a residential building; also GBP)
18:00 security consulting: start the new year with a site security plan (outlined '2027' + 3 plan rows; team of three)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-23"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")


def condo(size):
    tik = size == "tiktok"
    rows_data = [("Licensed guards", "for condominiums"), ("Mobile patrol", "checks on your property"),
                 ("Daily activity report", "after every shift")]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:{16 if tik else 15}px 0;border-top:2px solid #E3E5E9">
        <div style="width:40px;height:40px;flex:none;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center">
          <div style="width:14px;height:24px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(45deg) translate(-2px,-2px)"></div></div>
        <div><div data-qa="text" style="font-weight:700;font-size:{29 if tik else 28}px;color:{BLACK};white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:{23 if tik else 22}px;color:#5B6068;margin-top:2px;white-space:nowrap">{b}</div></div></div>''' for a, b in rows_data)
    card = f'''<div style="background:#fff;border-radius:20px;padding:{24 if tik else 22}px 30px {10 if tik else 8}px;box-shadow:0 26px 60px rgba(0,0,0,.55);{'' if tik else 'width:470px;'}">
      <div data-qa="text" style="font-weight:700;font-size:22px;letter-spacing:3px;text-transform:uppercase;color:{RED}">Condo · holiday coverage</div>
      <div data-qa="text" style="font-family:H;font-size:{46 if tik else 40}px;color:{BLACK};text-transform:uppercase;margin:4px 0 4px;line-height:1.2;padding-bottom:10px;white-space:nowrap">Your building, covered</div>{rows}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{112 if tik else 118}px">Residents away?<span class="a">We're still here.</span></h1>'''
    if tik:
        inner = S.header("CONDO BOARDS") + f'''<div style="flex:1"></div>{h}
        <div class="sub" data-qa="text" style="margin-top:26px;font-size:30px">Condo security through the holiday weeks.</div>
        <div style="margin:28px 0 34px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 10%, rgba(12,12,14,0) 30%, rgba(12,12,14,.6) 48%, {BLACK} 58%)"
        return S.page(size, "cps-guard-smiling-building-graded.jpg", 1000, "70% 40%", fade, inner, top=150)
    inner = S.header("CONDO BOARDS") + f'''
    <div style="margin-top:64px">{card}</div>
    <div style="flex:1"></div>{h}
    <div class="sub" data-qa="text" style="margin:24px 0 34px;font-size:31px">Condo security through the holiday weeks,<br>with a report after every shift.</div>''' + S.footer_quote()
    fade = f"linear-gradient(180deg, rgba(12,12,14,.45) 0%, rgba(12,12,14,0) 22%, rgba(12,12,14,0) 62%, {BLACK} 97%)"
    return S.page(size, "cps-guard-smiling-building-graded.jpg", 860, "62% 40%", fade, inner)


def plan(size):
    tik = size == "tiktok"
    items = [("01", "5-step risk assessment"), ("02", "A plan built around your site"), ("03", "Guards + tech, one partner")]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:22px;background:rgba(23,24,28,.92);border:2px solid #2B2D33;border-left:6px solid {RED};border-radius:14px;padding:{20 if tik else 17}px 24px;margin-top:14px">
        <div data-qa="text" style="font-family:H;font-size:{40 if tik else 38}px;color:{RED};width:52px;flex:none">{n}</div>
        <div data-qa="text" style="font-weight:700;font-size:{31 if tik else 30}px;white-space:nowrap">{t}</div></div>''' for n, t in items)
    year = f'''<div style="position:absolute;right:0;top:0;font-family:H;font-size:{104 if tik else 110}px;line-height:1.05;color:transparent;-webkit-text-stroke:3px {RED};letter-spacing:4px">2027</div>'''
    h = f'''<div style="position:relative;flex:none">{year}<h1 data-qa="text" style="font-size:{104 if tik else 110}px">New year.<span class="a">New security plan.</span></h1></div>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:26px;font-size:30px">Start the year with security built{'<br>' if tik else ' '}around your site.</div>'''
    if tik:
        inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:18px 0 34px">{rows}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.15) 12%, rgba(12,12,14,0) 30%, rgba(12,12,14,.7) 52%, {BLACK} 64%)"
        return S.page(size, "cps-team-three-looking.jpg", 900, "50% 40%", fade, inner, top=170)
    inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}{sub}
    <div style="margin:16px 0 32px">{rows}</div>''' + S.footer_quote()
    fade = f"linear-gradient(180deg, rgba(12,12,14,.5) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 45%, {BLACK} 82%)"
    return S.page(size, "cps-team-three-looking.jpg", 760, "50% 35%", fade, inner)


POSTS = [("CPS_34_business_condo_holiday_coverage", condo),
         ("CPS_35_business_security_plan_new_year", plan)]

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
