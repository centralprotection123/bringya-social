"""CPS posts for 2026-12-24 (Thursday, Christmas Eve), two business posts:
09:00 access control + alarm systems over the holiday break ('security panel' card, guard portrait at a garage door; also GBP)
18:00 Christmas Eve greeting + live camera / remote monitoring (team with CPS truck, two service cards)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-24"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")


def access(size):
    tik = size == "tiktok"
    rows_data = [("Access control", "Decide who gets in, and when"),
                 ("Alarm systems", "Set before you lock up"),
                 ("Alarm response", "Licensed guards, 24 hours")]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:{17 if tik else 14}px 0;border-top:2px solid #2B2D33">
        <div style="width:16px;height:16px;flex:none;background:{RED};transform:rotate(45deg);margin:0 6px"></div>
        <div><div data-qa="text" style="font-weight:700;font-size:{30 if tik else 28}px;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:{24 if tik else 22}px;color:{GREY};margin-top:3px;white-space:nowrap">{b}</div></div></div>''' for a, b in rows_data)
    display = f'''<div style="display:flex;align-items:center;justify-content:space-between;background:#050506;border:2px solid #2B2D33;border-radius:12px;padding:14px 20px;margin-bottom:14px">
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px;color:{GREY};text-transform:uppercase">System status</div>
        <div data-qa="text" style="display:flex;align-items:center;gap:10px;font-weight:700;font-size:22px;letter-spacing:3px;color:{RED};text-transform:uppercase">
          <span style="width:14px;height:14px;border-radius:50%;background:{RED};box-shadow:0 0 14px {RED}"></span>Armed</div></div>'''
    card = f'''<div style="background:rgba(23,24,28,.94);border:2px solid #2B2D33;border-radius:22px;padding:22px 26px {10 if tik else 6}px;box-shadow:0 26px 60px rgba(0,0,0,.6);{'' if tik else 'width:480px;'}">
      {display}{rows}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{96 if tik else 112}px">Holiday break?<span class="a">Control who gets in.</span></h1>'''
    if tik:
        inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}
        <div class="sub" data-qa="text" style="margin-top:24px;font-size:30px">Access control and alarm systems,<br>set up around your site.</div>
        <div style="margin:28px 0 34px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 10%, rgba(12,12,14,0) 30%, rgba(12,12,14,.65) 50%, {BLACK} 60%)"
        return S.page(size, "cps-guard-portrait-beard.jpg", 1000, "50% 6%", fade, inner, top=170)
    extra = f'''<style>body .photo {{ left: 430px; width: 650px; }}
      body .photo::after {{ background: linear-gradient(90deg, {BLACK} 0%, rgba(12,12,14,0) 30%), linear-gradient(180deg, rgba(12,12,14,.35) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 62%, {BLACK} 96%); }}</style>'''
    inner = extra + S.header("FOR BUSINESSES") + f'''
    <div style="margin-top:58px">{card}</div>
    <div style="flex:1"></div>{h}
    <div class="sub" data-qa="text" style="margin:22px 0 32px;font-size:31px">Access control and alarm systems, set up<br>around your site before the holiday break.</div>''' + S.footer_quote()
    return S.page(size, "cps-guard-portrait-beard.jpg", 900, "50% 14%", "none", inner)


def christmas(size):
    tik = size == "tiktok"
    cards = [("Live camera monitoring", "Your cameras, watched"), ("Remote monitoring", "Virtual guarding for your site")]
    cw = "" if tik else "flex:1;"
    cs = "".join(f'''<div style="{cw}background:rgba(23,24,28,.94);border:2px solid #2B2D33;border-top:6px solid {RED};border-radius:16px;padding:{22 if tik else 20}px 24px">
        <div data-qa="text" style="font-weight:700;font-size:{31 if tik else 28}px;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:{24 if tik else 22}px;color:{GREY};margin-top:6px;white-space:nowrap">{b}</div></div>''' for a, b in cards)
    wrap = f'display:flex;flex-direction:{"column" if tik else "row"};gap:16px'
    over = f'''<div data-qa="text" style="font-weight:700;font-size:24px;letter-spacing:4px;color:{RED};text-transform:uppercase;margin-bottom:14px;flex:none">December 24 · Christmas Eve</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{116 if tik else 120}px">Merry Christmas.<span class="a">Still on watch.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:24px;font-size:30px">Enjoy the night with your people.{'<br>' if tik else '<br>'}Our team keeps an eye on your site.</div>'''
    inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{over}{h}{sub}
    <div style="{wrap};margin:{30 if tik else 28}px 0 {34 if tik else 32}px">{cs}</div>''' + S.footer_quote()
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 12%, rgba(12,12,14,0) 30%, rgba(12,12,14,.7) 52%, {BLACK} 62%)"
        return S.page(size, "cps-team-truck-logo.jpg", 900, "50% 45%", fade, inner, top=200)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.5) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 45%, {BLACK} 86%)"
    return S.page(size, "cps-team-truck-logo.jpg", 760, "50% 40%", fade, inner)


POSTS = [("CPS_36_business_access_control_holiday", access),
         ("CPS_37_business_christmas_eve_monitoring", christmas)]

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
