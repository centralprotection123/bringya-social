"""CPS posts for 2026-12-27 (Sunday, quiet week between Christmas and New Year), two business posts:
09:00 Mobile patrol for closed / quiet properties ('before you close' to-do note; guard driving the patrol truck; also GBP)
18:00 Employee termination security ('staff exit plan' briefing form card; circular portrait cut-out of a CPS guard)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-27"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
P1 = "cps-guard-driving-patrol-graded.jpg"
P2 = "cps-guard-arms-crossed-outdoor-graded.jpg"


def patrol(size):
    tik = size == "tiktok"
    items = [("Lock up", False), ("Set the alarm", False), ("Book mobile patrol", True)]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:16px;margin-top:{16 if tik else 14}px">
        <div style="width:34px;height:34px;flex:none;border-radius:8px;background:{RED if hi else '#fff'};border:3px solid {RED if hi else '#8C8F96'};display:flex;align-items:center;justify-content:center">
          <div style="width:9px;height:17px;border-right:4px solid {'#fff' if hi else '#8C8F96'};border-bottom:4px solid {'#fff' if hi else '#8C8F96'};transform:rotate(45deg);margin-top:-4px"></div></div>
        <div data-qa="text" style="font-weight:{700 if hi else 600};font-size:{29 if tik else 27}px;white-space:nowrap;color:{RED if hi else BLACK}">{t}</div></div>''' for t, hi in items)
    note = f'''<div style="background:#F4F1EA;border-radius:6px;padding:26px 32px 28px;box-shadow:0 26px 60px rgba(0,0,0,.55);transform:rotate({1.5 if tik else 2}deg);position:relative;{'' if tik else 'width:420px;'}">
        <div style="position:absolute;top:-16px;left:50%;margin-left:-60px;width:120px;height:32px;background:rgba(211,20,27,.85);transform:rotate(-3deg)"></div>
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px;color:{GREY};text-transform:uppercase">Before you close</div>
        {rows}</div>'''
    chips = "".join(f'<div class="chip" style="flex:none"><span class="dot"></span><div data-qa="text" style="font-size:26px">{t}</div></div>'
                    for t in ["Varied routes &amp; start times", "Daily activity report"])
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 108}px">Quiet week?<span class="a">Patrols stay on.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Mobile patrol officers check your property<br>while you're away for the holidays.</div>'''
    if tik:
        inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:34px 0 0 8px;width:520px">{note}</div>
        <div style="display:flex;flex-direction:column;align-items:flex-start;gap:12px;margin:30px 0 36px">{chips}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 10%, rgba(12,12,14,0) 22%, rgba(12,12,14,0) 50%, {BLACK} 82%)"
        return S.page(size, P1, 860, "40% 12%", fade, inner, top=170)
    # feed: photo panel on the LEFT, note pinned top-right, text along the bottom
    extra = f'''<style>body .photo {{ width: 680px; right: auto; }}
      body .photo::after {{ background: linear-gradient(270deg, {BLACK} 0%, rgba(12,12,14,0) 32%), linear-gradient(180deg, rgba(12,12,14,.4) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 46%, {BLACK} 84%); }}</style>'''
    inner = extra + S.header("FOR BUSINESSES") + f'''
    <div style="margin-top:64px;align-self:flex-end;margin-right:6px">{note}</div>
    <div style="flex:1"></div>{h}{sub}
    <div style="display:flex;gap:14px;margin:26px 0 30px">{chips}</div>''' + S.footer_quote()
    return S.page(size, P1, 960, "38% 20%", "none", inner)


def exitplan(size):
    tik = size == "tiktok"
    fields = [("Service", "Employee termination security"),
              ("Guard", "Trained in communication"),
              ("Plan", "Built around your workplace"),
              ("Backed by", "24/7/365 dispatch")]
    fr = "".join(f'''<div style="display:flex;align-items:baseline;gap:18px;padding:{14 if tik else 12}px 0;border-top:2px dashed #D5D7DB">
        <div data-qa="text" style="flex:none;width:{150 if tik else 140}px;font-weight:700;font-size:18px;letter-spacing:2.5px;color:{RED};text-transform:uppercase">{a}</div>
        <div data-qa="text" style="font-weight:600;font-size:{27 if tik else 25}px;color:{BLACK};white-space:nowrap">{b}</div></div>''' for a, b in fields)
    card = f'''<div style="background:#fff;border-radius:18px;padding:24px 30px 14px;box-shadow:0 26px 60px rgba(0,0,0,.55);{'' if tik else 'width:600px;'}">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">
          <div data-qa="text" style="font-family:H;font-size:38px;line-height:1.3;padding-bottom:4px;letter-spacing:1px;color:{BLACK};text-transform:uppercase">Staff exit plan</div>
          <div data-qa="text" style="font-weight:700;font-size:17px;letter-spacing:2px;color:#fff;background:{BLACK};padding:8px 14px;border-radius:8px">PLANNED</div></div>
        {fr}</div>'''
    d = 310 if tik else 440
    circle = f'''<div style="width:{d}px;height:{d}px;border-radius:50%;border:8px solid {RED};box-shadow:0 0 0 10px rgba(211,20,27,.18), 0 30px 70px rgba(0,0,0,.6);
        background:url(file://{S.BK}photos/{P2}) 50% 12%/115% auto no-repeat;flex:none"></div>'''
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 106}px">Staff changes?<span class="a">Keep exits calm.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">A trained guard on site for planned<br>employee terminations, handled with respect.</div>'''
    glow = f'''<style>body {{ background: radial-gradient(900px 700px at 78% 22%, #2A0A0C 0%, {BLACK} 62%); }}</style>'''
    if tik:
        inner = glow + S.header("FOR EMPLOYERS") + f'''
        <div style="display:flex;justify-content:center;margin-top:26px;margin-bottom:0px">{circle}</div>
        <div style="flex:1"></div>{h}{sub}
        <div style="margin:28px 0 30px">{card}</div>''' + S.footer_quote()
        return S.page(size, P2, 0, "50% 0%", "none", inner)
    inner = glow + S.header("FOR EMPLOYERS") + f'''
    <div style="position:relative;height:{d}px;margin-top:-10px">
      <div style="position:absolute;right:10px;top:0">{circle}</div>
      <div style="position:absolute;left:0;top:{d - 250}px;z-index:3">{card}</div></div>
    <div style="flex:1"></div>{h}{sub}<div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P2, 0, "50% 0%", "none", inner)


POSTS = [("CPS_42_business_mobile_patrol_quiet_week", patrol),
         ("CPS_43_business_employee_termination", exitplan)]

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
