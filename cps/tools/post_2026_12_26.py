"""CPS posts for 2026-12-26 (Saturday, Boxing Day), two business posts:
09:00 Boxing Day retail & loss prevention ('store tag' hang-tag card; two CPS guards in a mall; also GBP)
18:00 Fire watch ('before / after' status card: system offline -> fire watch on; guard at the patrol truck)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-26"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")


def boxing(size):
    tik = size == "tiktok"
    rows_data = ["Retail &amp; loss prevention guards", "Daily activity reports", "24/7/365 dispatch"]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:14px;margin-top:{18 if tik else 16}px">
        <div style="width:13px;height:13px;flex:none;background:{RED};transform:rotate(45deg)"></div>
        <div data-qa="text" style="font-weight:600;font-size:{27 if tik else 25}px;white-space:nowrap;color:{BLACK}">{t}</div></div>''' for t in rows_data)
    # white hang tag with a punched hole and string
    tagcard = f'''<div style="position:relative;{'' if tik else 'width:500px;'}transform:rotate({-1 if tik else -1.5}deg);transform-origin:20% 0">
      <div style="background:#fff;border-radius:22px 22px 22px 22px;padding:26px 30px 26px 74px;box-shadow:0 26px 60px rgba(0,0,0,.55);position:relative">
        <div style="position:absolute;left:24px;top:50%;margin-top:-14px;width:28px;height:28px;border-radius:50%;background:{BLACK};box-shadow:inset 0 0 0 5px #D9DCE1"></div>
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px;color:{RED};text-transform:uppercase">Store coverage · Dec 26</div>
        {rows}</div></div>'''
    over = f'''<div data-qa="text" style="font-weight:700;font-size:24px;letter-spacing:4px;color:{RED};text-transform:uppercase;margin-bottom:14px;flex:none">December 26 · Boxing Day</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{90 if tik else 108}px">Boxing Day crowds?<span class="a">Guards on the floor.</span></h1>'''
    if tik:
        sub = '''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Retail and loss prevention guards<br>for your busiest store days.</div>'''
        inner = S.header("FOR RETAILERS") + f'''<div style="flex:1"></div>{over}{h}{sub}
        <div style="margin:30px 0 38px 6px">{tagcard}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 8%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 52%, rgba(12,12,14,.75) 66%, {BLACK} 76%)"
        return S.page(size, "cps-guards-duo-mall.jpg", 1000, "50% 16%", fade, inner, top=150)
    # feed: photo on the RIGHT, tag card hanging top-left, text along the bottom
    extra = f'''<style>body .photo {{ left: auto; right: 0; width: 700px; }}
      body .photo::after {{ background: linear-gradient(90deg, {BLACK} 0%, rgba(12,12,14,0) 34%), linear-gradient(180deg, rgba(12,12,14,.35) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 50%, {BLACK} 86%); }}</style>'''
    sub = '''<div class="sub" data-qa="text" style="margin:22px 0 30px;font-size:30px">Retail and loss prevention guards for<br>your busiest store days.</div>'''
    inner = extra + S.header("FOR RETAILERS") + f'''
    <div style="margin-top:70px;align-self:flex-start">{tagcard}</div>
    <div style="flex:1"></div>{over}{h}{sub}''' + S.footer_quote()
    return S.page(size, "cps-guards-duo-mall.jpg", 980, "50% 26%", "none", inner)


def firewatch(size):
    tik = size == "tiktok"
    fs = 25

    def side(label, title, color, bg, border, items):
        its = "".join(f'''<div style="display:flex;align-items:center;gap:12px;margin-top:12px">
            <div style="width:12px;height:12px;flex:none;background:{color};transform:rotate(45deg)"></div>
            <div data-qa="text" style="font-weight:600;font-size:{fs - 3}px;white-space:nowrap;color:#D9DCE1">{t}</div></div>''' for t in items)
        return f'''<div style="flex:1;background:{bg};border:2px solid {border};border-radius:18px;padding:20px 24px 22px">
          <div data-qa="text" style="font-weight:700;font-size:18px;letter-spacing:3px;color:{color};text-transform:uppercase">{label}</div>
          <div data-qa="text" style="font-family:H;font-size:40px;line-height:1.3;padding-bottom:6px;letter-spacing:1px;text-transform:uppercase;margin-top:6px;white-space:nowrap">{title}</div>
          {its}</div>'''
    before = side("Before", "System offline", GREY, "rgba(23,24,28,.94)", "#2B2D33", ["Fire alarm out of service", "Sprinklers under repair"])
    after = side("After", "Fire watch on", RED, "rgba(40,10,12,.94)", RED, ["Guard patrols the site", "Rounds in daily reports"])
    arrow = f'''<div style="flex:none;width:56px;height:56px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center;align-self:center;margin:0 -14px;z-index:3;box-shadow:0 8px 20px rgba(0,0,0,.5)">
        <div style="width:18px;height:18px;border-right:5px solid #fff;border-bottom:5px solid #fff;transform:rotate(-45deg);margin-left:-8px"></div></div>'''
    card = f'''<div style="display:flex;flex-direction:row;box-shadow:0 26px 60px rgba(0,0,0,.5)">{before}{arrow}{after}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{104 if tik else 110}px">Fire system down?<span class="a">Fire watch is on.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:24px;font-size:30px">Our fire watch guards patrol your building<br>or site until the system is back.</div>'''
    inner = S.header("FOR BUILDINGS &amp; SITES") + f'''<div style="flex:1"></div>{h}{sub}
    <div style="margin:{30 if tik else 28}px 0 {34 if tik else 30}px">{card}</div>''' + S.footer_quote()
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 12%, rgba(12,12,14,0) 60%, {BLACK} 92%)"
        return S.page(size, "cps-guard-truck-vest.jpg", 820, "50% 0%", fade, inner, top=180)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 36%, {BLACK} 70%), linear-gradient(90deg, rgba(12,12,14,.0) 40%, rgba(12,12,14,.0) 100%)"
    return S.page(size, "cps-guard-truck-vest.jpg", 820, "50% 2%", fade, inner)


POSTS = [("CPS_40_business_boxing_day_retail", boxing),
         ("CPS_41_business_fire_watch", firewatch)]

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
