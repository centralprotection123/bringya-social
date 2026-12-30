"""CPS posts for 2026-12-31 (Thursday, New Year's Eve):
09:00 Flaggers & traffic control (STOP/SLOW paddle signs over a guard portrait; also GBP)
18:00 Condo & residential security on New Year's Eve (countdown clock card; team of three in a parkade)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-31"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
P1 = "cps-guard-cap-outdoor-2.jpg"
P2 = "cps-team-three-closeup.jpg"


def chips(items, row=False):
    gap = "14px"
    d = "row;flex-wrap:wrap" if row else "column"
    return f'<div style="display:flex;flex-direction:{d};gap:{gap};flex:none">' + "".join(
        f'<div class="chip" style="{"" if row else "align-self:flex-start"}"><span class="dot"></span><div data-qa="text">{t}</div></div>' for t in items) + "</div>"


def signs(scale=1.0):
    s = scale
    oct_ = f'''<div style="position:relative;width:{int(210*s)}px;height:{int(210*s)}px;flex:none;filter:drop-shadow(0 14px 26px rgba(0,0,0,.55))">
      <div style="position:absolute;inset:0;background:#fff;clip-path:polygon(29.3% 0,70.7% 0,100% 29.3%,100% 70.7%,70.7% 100%,29.3% 100%,0 70.7%,0 29.3%)"></div>
      <div style="position:absolute;inset:{int(9*s)}px;background:{RED};clip-path:polygon(29.3% 0,70.7% 0,100% 29.3%,100% 70.7%,70.7% 100%,29.3% 100%,0 70.7%,0 29.3%);display:flex;align-items:center;justify-content:center">
      <div data-qa="text" style="font-family:H;font-size:{int(64*s)}px;color:#fff;letter-spacing:2px">STOP</div></div></div>'''
    dia = f'''<div style="position:relative;width:{int(200*s)}px;height:{int(200*s)}px;flex:none;filter:drop-shadow(0 14px 26px rgba(0,0,0,.55))">
      <div style="position:absolute;inset:0;background:{BLACK};clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)"></div>
      <div style="position:absolute;inset:{int(8*s)}px;background:#fff;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);display:flex;align-items:center;justify-content:center">
      <div data-qa="text" style="font-family:H;font-size:{int(50*s)}px;color:{BLACK};letter-spacing:2px">SLOW</div></div></div>'''
    return f'<div style="display:flex;align-items:center;gap:{int(22*s)}px;flex:none">{oct_}{dia}</div>'


def flaggers(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 106}px">Busy site gate?<span class="a">We send flaggers.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:24px;font-size:30px">Flaggers and traffic control for<br>construction sites and events.</div>'''
    ch = ["Flaggers &amp; traffic control", "Recruiting &amp; overtime handled", "24/7/365 dispatch"]
    grade = '<style>body .photo { filter: saturate(.25); }</style>'
    if tik:
        inner = grade + S.header("FOR SITE MANAGERS") + f'''<div style="margin-top:250px">{signs(0.9)}</div>
        <div style="flex:1"></div>{h}{sub}<div style="margin:28px 0 34px">{chips(ch)}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.2) 10%, rgba(12,12,14,.1) 40%, rgba(12,12,14,.75) 62%, {BLACK} 74%)"
        return S.page(size, P1, 1000, "62% 30%", fade, inner, top=250)
    fade = f"linear-gradient(90deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 45%), linear-gradient(180deg, rgba(12,12,14,.35) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,.1) 45%, rgba(12,12,14,.85) 66%, {BLACK} 80%)"
    inner = grade + S.header("FOR SITE MANAGERS") + f'''<div style="margin-top:70px">{signs(0.95)}</div>
    <div style="flex:1"></div>{h}{sub}<div style="margin:26px 0 30px">{chips(ch, row=True)}</div>''' + S.footer_quote()
    return S.page(size, P1, 880, "70% 30%", fade, inner)


def clock_card(tik):
    rows = [("Guards", "On site tonight"), ("Access", "Access control"), ("Dispatch", "24/7/365")]
    rr = "".join(f'''<div style="display:flex;justify-content:space-between;align-items:center;gap:16px;padding:13px 0;border-top:2px solid #2B2D33">
      <div data-qa="text" style="font-weight:700;font-size:17px;letter-spacing:2.5px;color:{GREY};text-transform:uppercase;white-space:nowrap">{a}</div>
      <div style="display:flex;align-items:center;gap:10px"><div data-qa="text" style="font-weight:700;font-size:{26 if tik else 24}px;white-space:nowrap">{b}</div>
      <div data-qa="text" style="font-weight:700;font-size:15px;letter-spacing:2px;background:{RED};padding:5px 9px;border-radius:6px">ON</div></div></div>''' for a, b in rows)
    return f'''<div style="background:rgba(18,19,23,.97);border:2px solid #2B2D33;border-radius:20px;padding:22px 26px 8px;box-shadow:0 22px 50px rgba(0,0,0,.55);width:{560 if tik else 450}px;flex:none">
      <div style="display:flex;justify-content:space-between;align-items:center">
        <div data-qa="text" style="font-weight:700;font-size:17px;letter-spacing:3px;color:{GREY};white-space:nowrap">DEC 31 · NIGHT SHIFT</div>
        <div style="width:14px;height:14px;border-radius:50%;background:{RED};box-shadow:0 0 14px {RED}"></div></div>
      <div data-qa="text" style="font-family:H;font-size:{108 if tik else 88}px;line-height:1.45;color:#fff;letter-spacing:2px;margin:0 0 -2px;white-space:nowrap">23:59<span style="color:{RED}">:59</span></div>{rr}</div>'''


def newyear(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{96 if tik else 98}px">Happy New Year.<span class="a">We're on shift.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Condo and residential guards, backed<br>by our 24/7/365 dispatch centre.</div>'''
    grade = '<style>body .photo { filter: saturate(.85) brightness(.9); }</style>'
    if tik:
        inner = grade + S.header("FOR CONDO BOARDS") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:28px 0 34px">{clock_card(True)}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 14%, rgba(12,12,14,0) 50%, rgba(12,12,14,.8) 80%, {BLACK} 96%)"
        return S.page(size, P2, 330, "50% 17%", fade, inner, top=420)
    fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 12%, rgba(12,12,14,0) 55%, rgba(12,12,14,.85) 82%, {BLACK} 96%)"
    sub2 = '''<div class="sub" data-qa="text" style="font-size:30px">Condo and residential guards, backed by our 24/7/365 dispatch centre.</div>'''
    inner = grade + S.header("FOR CONDO BOARDS") + f'''<div style="flex:1"></div>{h}
    <div style="display:flex;gap:34px;align-items:center;margin:24px 0 30px"><div style="flex:1">{sub2}</div>{clock_card(False)}</div>''' + S.footer_quote()
    return S.page(size, P2, 400, "50% 18%", fade, inner, top=180)


POSTS = [("CPS_51_business_flaggers_traffic_control", flaggers),
         ("CPS_52_business_condo_new_years_eve", newyear)]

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
