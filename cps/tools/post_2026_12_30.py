"""CPS posts for 2026-12-30 (Wednesday, quiet week between Christmas and New Year):
09:00 Daily activity reports / accountability (report-sheet card beside a full-height parkade portrait; also GBP)
18:00 Truck yards (yard-map coverage card: gate / fence line / lot; guard at CPS truck)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-30"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
P1 = "cps-guard-woman-fullbody-garage.jpg"
P2 = "cps-guard-truck-logo-blond.jpg"


def report(size):
    tik = size == "tiktok"
    rows = [("Patrols", "Logged every shift"),
            ("Routes", "Varied start points"),
            ("Dispatch", "24/7/365"),
            ("Report", "Sent to you daily")]
    rr = "".join(f'''<div style="display:flex;justify-content:space-between;align-items:center;gap:18px;padding:{15 if tik else 13}px 0;border-top:2px solid #E4E6EA">
        <div data-qa="text" style="font-weight:700;font-size:18px;letter-spacing:2.5px;color:#6B7079;text-transform:uppercase;white-space:nowrap">{a}</div>
        <div style="display:flex;align-items:center;gap:12px"><div data-qa="text" style="font-weight:700;font-size:{27 if tik else 25}px;color:{BLACK};white-space:nowrap">{b}</div>
        <div style="width:30px;height:30px;border-radius:50%;background:{RED};flex:none;display:flex;align-items:center;justify-content:center"><div style="width:12px;height:7px;border-left:3px solid #fff;border-bottom:3px solid #fff;transform:rotate(-45deg) translate(1px,-1px)"></div></div></div></div>''' for a, b in rows)
    card = f'''<div style="background:#fff;border-radius:20px;padding:{24 if tik else 22}px 28px 10px;box-shadow:0 22px 50px rgba(0,0,0,.5);border-top:10px solid {RED}">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">
        <div data-qa="text" style="font-family:H;font-size:{36 if tik else 34}px;color:{BLACK};letter-spacing:1px;text-transform:uppercase;white-space:nowrap">Daily activity report</div>
        <div data-qa="text" style="font-weight:700;font-size:16px;letter-spacing:2px;color:#fff;background:{BLACK};padding:8px 12px;border-radius:8px;white-space:nowrap">TO CLIENT</div></div>{rr}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{104 if tik else 108}px">Every shift.<span class="a">On the record.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:24px;font-size:30px">Daily activity reports, so you know<br>what happened on your site.</div>'''
    if tik:
        inner = S.header("FOR PROPERTY MANAGERS") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:30px 0 36px;width:680px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 10%, rgba(12,12,14,0) 30%, rgba(12,12,14,.7) 44%, {BLACK} 56%)"
        return S.page(size, P1, 1300, "50% 30%", fade, inner, top=140)
    extra = f'''<style>body .photo {{ right: auto; width: 520px; }}
      body .photo::after {{ background: linear-gradient(270deg, {BLACK} 0%, rgba(12,12,14,0) 30%), linear-gradient(180deg, rgba(12,12,14,.4) 0%, rgba(12,12,14,0) 16%, rgba(12,12,14,0) 50%, rgba(12,12,14,.85) 66%, {BLACK} 78%); }}</style>'''
    inner = extra + S.header("FOR PROPERTY MANAGERS") + f'''
    <div style="margin:70px 0 0 430px;width:522px">{card}</div>
    <div style="flex:1"></div>{h}{sub}
    <div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P1, 1350, "50% 22%", "none", inner)


def yard(size):
    tik = size == "tiktok"
    pts = [("1", "Gate", "Guard on site"),
           ("2", "Fence line", "Mobile patrol, varied routes"),
           ("3", "The lot", "Live camera monitoring")]
    W, Hm = (300, 230) if not tik else (300, 230)
    # mini yard map: dashed fence, gate gap, 3 numbered pins
    pin = lambda n, x, y: f'<div style="position:absolute;left:{x}px;top:{y}px;width:44px;height:44px;border-radius:50%;background:{RED};border:3px solid #fff;color:#fff;font-family:H;font-size:22px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(0,0,0,.5)">{n}</div>'
    trucks = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:64px;height:24px;border-radius:5px;background:#3A3D45"></div>' for x, y in [(40, 40), (40, 76), (40, 112), (190, 40), (190, 76)])
    mp = f'''<div data-qa="mock" style="position:relative;flex:none;width:{W}px;height:{Hm}px;background:#101114;border-radius:14px">
      <div style="position:absolute;left:16px;top:16px;right:16px;bottom:16px;border:3px dashed {RED};border-bottom:none;border-radius:6px 6px 0 0"></div>
      <div style="position:absolute;left:16px;bottom:16px;width:96px;border-top:3px dashed {RED}"></div>
      <div style="position:absolute;right:16px;bottom:16px;width:96px;border-top:3px dashed {RED}"></div>
      {trucks}{pin("1", 128, 166)}{pin("2", 246, 92)}{pin("3", 120, 62)}</div>'''
    leg = "".join(f'''<div style="display:flex;align-items:center;gap:14px;{'' if i == 0 else 'margin-top:14px;'}">
        <div data-qa="text" style="flex:none;width:40px;height:40px;border-radius:50%;background:{RED};font-family:H;font-size:21px;display:flex;align-items:center;justify-content:center">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:16px;letter-spacing:2.5px;color:{RED};text-transform:uppercase;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:700;font-size:{26 if tik else 24}px;white-space:nowrap">{b}</div></div></div>''' for i, (n, a, b) in enumerate(pts))
    if tik:
        card = f'''<div style="background:rgba(23,24,28,.96);border:2px solid #2B2D33;border-radius:20px;padding:24px;display:flex;gap:26px;align-items:center;box-shadow:0 20px 44px rgba(0,0,0,.5)">{mp}<div>{leg}</div></div>'''
    else:
        card = f'''<div style="background:rgba(23,24,28,.96);border:2px solid #2B2D33;border-radius:20px;padding:24px;box-shadow:0 20px 44px rgba(0,0,0,.5)">
          <div data-qa="text" style="font-weight:700;font-size:17px;letter-spacing:3px;color:{GREY};margin-bottom:14px;white-space:nowrap">YARD COVERAGE PLAN</div>{mp}<div style="margin-top:20px">{leg}</div></div>'''
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 104}px">Truck yard?<span class="a">Covered end to end.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:24px;font-size:30px">Guards, patrols and cameras planned<br>around your yard, with one partner.</div>'''
    grade = '<style>body .photo { filter: saturate(.8) brightness(.9); }</style>'
    if tik:
        inner = grade + S.header("FOR TRUCK YARDS") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:30px 0 36px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 12%, rgba(12,12,14,0) 30%, rgba(12,12,14,.75) 46%, {BLACK} 58%)"
        return S.page(size, P2, 1250, "50% 20%", fade, inner, top=80)
    extra = f'''<style>body .photo {{ left: auto; width: 640px; }}
      body .photo::after {{ background: linear-gradient(90deg, {BLACK} 0%, rgba(12,12,14,0) 30%), linear-gradient(180deg, rgba(12,12,14,.4) 0%, rgba(12,12,14,0) 16%, rgba(12,12,14,0) 50%, rgba(12,12,14,.85) 66%, {BLACK} 78%); }}</style>'''
    inner = grade + extra + S.header("FOR TRUCK YARDS") + f'''
    <div style="margin-top:44px;width:470px">{card}</div>
    <div style="flex:1"></div>{h}{sub}
    <div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P2, 1350, "50% 18%", "none", inner)


POSTS = [("CPS_49_business_daily_activity_reports", report),
         ("CPS_50_business_truck_yard_coverage", yard)]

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
