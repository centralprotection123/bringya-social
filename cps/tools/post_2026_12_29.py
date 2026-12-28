"""CPS posts for 2026-12-29 (Tuesday, quiet week between Christmas and New Year):
09:00 Cannabis store security (coverage stack beside a portrait; mall guard with glasses; also GBP)
18:00 24-hour alarm response (notification-style alert stack; woman guard in the patrol truck window)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-29"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
P1 = "cps-guard-mall-portrait-glasses.jpg"
P2 = "cps-guard-truck-window.jpg"


def cannabis(size):
    tik = size == "tiktok"
    rows = [("On the floor", "Trained guards"),
            ("On the walls", "Cameras + alarm systems"),
            ("Behind the team", "24/7/365 dispatch")]
    stack = "".join(f'''<div style="background:rgba(23,24,28,.95);border:2px solid #2B2D33;border-left:8px solid {RED};border-radius:14px;padding:{18 if tik else 16}px 26px;{'' if i == 0 else 'margin-top:14px;'}box-shadow:0 18px 40px rgba(0,0,0,.45)">
        <div data-qa="text" style="font-weight:700;font-size:18px;letter-spacing:3px;color:{RED};text-transform:uppercase;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:700;font-size:{31 if tik else 29}px;margin-top:4px;white-space:nowrap">{b}</div></div>''' for i, (a, b) in enumerate(rows))
    h = f'''<h1 data-qa="text" style="font-size:{104 if tik else 108}px">Cannabis store?<span class="a">Guards + cameras.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:26px;font-size:30px">Guards and security tech from one partner,<br>for cannabis retail and facilities.</div>'''
    if tik:
        inner = S.header("FOR CANNABIS RETAIL") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:30px 0 36px;width:640px">{stack}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 14%, rgba(12,12,14,0) 42%, rgba(12,12,14,.75) 62%, {BLACK} 80%), linear-gradient(90deg, rgba(12,12,14,.92) 0%, rgba(12,12,14,.6) 18%, rgba(12,12,14,0) 36%)"
        return S.page(size, P1, 900, "55% 12%", fade, inner, top=330)
    # feed: portrait panel on the right, coverage stack on the left
    extra = f'''<style>body .photo {{ left: auto; width: 620px; }}
      body .photo::after {{ background: linear-gradient(90deg, {BLACK} 0%, rgba(12,12,14,0) 34%), linear-gradient(180deg, rgba(12,12,14,.35) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 44%, rgba(12,12,14,.8) 62%, {BLACK} 76%); }}</style>'''
    inner = extra + S.header("FOR CANNABIS RETAIL") + f'''
    <div style="margin-top:92px;width:470px">{stack}</div>
    <div style="flex:1"></div>{h}{sub}
    <div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P1, 1350, "54% 12%", "none", inner)


def alarm(size):
    tik = size == "tiktok"
    notes = [("ALARM", "After hours", "Alarm goes off at your site"),
             ("DISPATCH", "24/7/365", "Our dispatch centre takes the call"),
             ("GUARD", "24-hour alarm response", "A guard attends your site")]
    st = ""
    for i, (k, t, b) in enumerate(notes):
        last = i == len(notes) - 1
        st += f'''<div style="display:flex;align-items:center;gap:20px;background:{'#fff' if last else 'rgba(255,255,255,.93)'};border-radius:20px;padding:{18 if tik else 15}px 24px;{'' if i == 0 else 'margin-top:12px;'}box-shadow:0 18px 44px rgba(0,0,0,.45);{'' if last else 'margin-right:' + str((2 - i) * 18) + 'px;'}">
          <div data-qa="text" style="flex:none;width:58px;height:58px;border-radius:16px;background:{RED if last else BLACK};color:#fff;font-family:H;font-size:30px;display:flex;align-items:center;justify-content:center">{i + 1}</div>
          <div style="flex:1;min-width:0">
            <div style="display:flex;justify-content:space-between;gap:16px">
              <div data-qa="text" style="font-weight:700;font-size:17px;letter-spacing:2.5px;color:{RED};white-space:nowrap">{k}</div>
              <div data-qa="text" style="font-weight:600;font-size:17px;color:#6B7079;white-space:nowrap">{t}</div></div>
            <div data-qa="text" style="font-weight:700;font-size:{28 if tik else 27}px;color:{BLACK};margin-top:3px;white-space:nowrap">{b}</div></div></div>'''
    h = f'''<h1 data-qa="text" style="font-size:{104 if tik else 108}px">Night alarm?<span class="a">We send a guard.</span></h1>'''
    grade = '<style>body .photo { filter: saturate(.45) brightness(.92); }</style>'
    if tik:
        inner = grade + S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}
        <div style="margin:34px 0 36px">{st}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 12%, rgba(12,12,14,0) 30%, rgba(12,12,14,.3) 58%, {BLACK} 92%)"
        return S.page(size, P2, 1250, "50% 22%", fade, inner, top=80)
    inner = grade + S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>{h}
    <div style="margin:30px 0 30px;width:720px">{st}</div>''' + S.footer_quote()
    fade = f"linear-gradient(180deg, rgba(12,12,14,.5) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 40%, rgba(12,12,14,.55) 62%, {BLACK} 92%), linear-gradient(270deg, rgba(12,12,14,.0) 40%, rgba(12,12,14,.35) 100%)"
    return S.page(size, P2, 900, "50% 26%", fade, inner)


POSTS = [("CPS_47_business_cannabis_store", cannabis),
         ("CPS_48_business_alarm_response_night", alarm)]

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
