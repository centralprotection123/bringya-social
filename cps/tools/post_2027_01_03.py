"""CPS posts for 2027-01-03 (Sunday; January sales / winter travel):
09:00 Retail & loss prevention (half photo right + white 'Loss prevention plan' card left; also GBP)
18:00 Hotel security (full-bleed portrait + red door-hanger card hanging over the photo)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2027-01-03"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
BK = S.BK
P1 = "cps-guard-mall-woman-white-shirt.jpg"
P2 = "cps-guard-portrait-vest.jpg"


def overline(t, size=24):
    return f'''<div data-qa="text" style="align-self:flex-start;font-weight:700;font-size:{size}px;letter-spacing:3px;color:#fff;text-transform:uppercase;
    border-left:6px solid {RED};padding:4px 0 4px 16px;white-space:nowrap;flex:none">{t}</div>'''


def plan_card(w, big=False):
    rows = [("01", "Guards on the floor"), ("02", "Cameras watched live"), ("03", "Daily activity reports")]
    fs = 30 if big else 28
    r = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:{18 if big else 16}px 0;border-top:2px solid #E6E8EC">
      <div data-qa="text" style="font-family:H;font-size:{40 if big else 36}px;color:{RED};line-height:1.15;padding-bottom:6px;margin-bottom:-6px;width:52px;flex:none">{n}</div>
      <div data-qa="text" style="font-weight:700;font-size:{fs}px;color:{BLACK};white-space:nowrap">{t}</div></div>''' for n, t in rows)
    return f'''<div style="width:{w}px;flex:none;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 26px 60px rgba(0,0,0,.6)">
      <div data-qa="text" style="background:{RED};color:#fff;font-weight:700;font-size:{22 if big else 20}px;letter-spacing:2.5px;padding:14px 26px;text-transform:uppercase;white-space:nowrap">Loss prevention plan</div>
      <div style="padding:6px 26px 8px">{r}</div></div>'''


def retail(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 104}px">January sales?<span class="a">Keep stock safe.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Retail and loss prevention guards, with<br>cameras and live monitoring from one partner.</div>'''
    if tik:
        # photo: top band, guard's face + vest; bottom (with the corner mark) faded out
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 14%, rgba(12,12,14,0) 62%, rgba(12,12,14,.9) 88%, {BLACK} 100%)"
        inner = S.header("FOR RETAILERS") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="height:32px"></div>{plan_card(560, True)}<div style="height:34px"></div>''' + S.footer_quote()
        return S.page(size, P1, 720, "50% 15%", fade, inner, top=160)
    # feed: photo on the right 62%, faded into black on the left and bottom; card on the left
    css = f'''<style>.photo{{left:410px;background-size:cover}}
    .photo::after{{background:linear-gradient(90deg,{BLACK} 0%,rgba(12,12,14,0) 30%),linear-gradient(180deg,rgba(12,12,14,.35) 0%,rgba(12,12,14,0) 15%,rgba(12,12,14,0) 62%,{BLACK} 96%) !important}}</style>'''
    inner = css + S.header("FOR RETAILERS") + f'''<div style="height:96px"></div>
    <div style="margin-bottom:26px">{overline("Retail &amp; loss prevention")}</div>{plan_card(470)}
    <div style="flex:1"></div>{h}{sub}<div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P1, 900, "50% 18%", "none", inner)


def hanger(w, big=False):
    rows = ["Trained guards on site", "Access control", "24/7/365 dispatch"]
    r = "".join(f'''<div style="display:flex;align-items:center;gap:14px;padding:{15 if big else 13}px 0;border-top:2px solid rgba(255,255,255,.28)">
      <span style="width:13px;height:13px;background:#fff;transform:rotate(45deg);flex:none"></span>
      <div data-qa="text" style="font-weight:700;font-size:{27 if big else 25}px;color:#fff;white-space:nowrap">{t}</div></div>''' for t in rows)
    hole = 86 if big else 78
    return f'''<div style="width:{w}px;flex:none;background:{RED};border-radius:{w//2}px {w//2}px 22px 22px;padding:{40 if big else 36}px 30px 26px;
      box-shadow:0 30px 70px rgba(0,0,0,.6);display:flex;flex-direction:column;align-items:stretch;transform:rotate(-3deg)">
      <div style="width:{hole}px;height:{hole}px;border-radius:50%;background:{BLACK};align-self:center;flex:none;box-shadow:inset 0 4px 10px rgba(0,0,0,.6)"></div>
      <div data-qa="text" style="margin-top:20px;font-weight:700;font-size:{19 if big else 18}px;letter-spacing:3px;color:rgba(255,255,255,.85);text-transform:uppercase;text-align:center">Night shift</div>
      <div data-qa="text" style="font-family:H;font-size:{58 if big else 52}px;line-height:1.15;margin-top:20px;padding-bottom:10px;margin-bottom:-6px;text-transform:uppercase;text-align:center;color:#fff">On duty</div>
      <div style="margin-top:12px">{r}</div></div>'''


def hotel(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 104}px">Guests resting?<span class="a">Guards on duty.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Hotel security with trained guards and access<br>control, backed by our 24/7/365 dispatch centre.</div>'''
    grade = '<style>body .photo { filter: saturate(.7) brightness(.78) contrast(1.05); }</style>'
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 12%, rgba(12,12,14,0) 38%, rgba(12,12,14,.92) 53%, {BLACK} 61%)"
        inner = grade + S.header("FOR HOTELS") + f'''<div style="height:190px"></div>
        <div style="display:flex;justify-content:flex-end;flex:none;padding-right:0">{hanger(400, True)}</div>
        <div style="flex:1"></div>{h}{sub}<div style="height:40px"></div>''' + S.footer_quote()
        return S.page(size, P2, 1920, "30% 0%", fade, inner, top=0)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.5) 0%, rgba(12,12,14,0) 15%, rgba(12,12,14,0) 37%, rgba(12,12,14,.92) 55%, {BLACK} 64%)"
    inner = grade + S.header("FOR HOTELS") + f'''<div style="height:110px"></div>
    <div style="display:flex;justify-content:flex-end;flex:none;padding-right:0">{hanger(370)}</div>
    <div style="flex:1"></div>{h}{sub}<div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P2, 1350, "0% 0%", fade, inner)


POSTS = [("CPS_57_business_retail_loss_prevention", retail),
         ("CPS_58_business_hotel_security", hotel)]

if __name__ == "__main__":
    report_ = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"{TMP}/{name}_{size}.html"
                open(html, "w").write(fn(size))
                pg.goto("file://" + html)
                pg.wait_for_timeout(500)
                report_[f"{name}_{size}"] = pg.evaluate(S.QA_JS, size == "tiktok")
                png = OUT + f"{name}_{size}_{w}x{h}.png"
                pg.screenshot(path=png)
                Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92)
                os.remove(png)
                pg.close()
        b.close()
    print(json.dumps(report_, indent=1))
