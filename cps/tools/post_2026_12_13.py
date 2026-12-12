"""CPS posts for 2026-12-13 (Sunday): business (holiday shopping rush: retail & loss prevention coverage;
bold type + paper coverage ticket, no photo) and training (start with ABST, keep building: course menu card
with a real graded guard photo band)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-13"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def business(size):
    tik = size == "tiktok"
    items = [("Retail & loss prevention guards", "On the floor"),
             ("Live camera monitoring", "Eyes on screen"),
             ("24/7/365 dispatch", "Always answers"),
             ("Daily activity reports", "Every shift")]
    rows = "".join(f'''<div style="display:flex;justify-content:space-between;align-items:center;padding:{14 if tik else 11}px 0;border-bottom:2px dashed #C9CCD2">
        <div data-qa="text" style="font-weight:700;font-size:29px;color:{BLACK};white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-family:M;font-size:21px;color:{RED};white-space:nowrap">{b}</div></div>''' for a, b in items)
    ticket = f'''<div style="position:relative;background:#F6F5F1;border-radius:6px;padding:{30 if tik else 24}px 34px {30 if tik else 22}px;
        transform:rotate(-1.6deg);box-shadow:0 30px 60px rgba(0,0,0,.55), 0 4px 10px rgba(0,0,0,.4);margin:{40 if tik else 30}px 6px {46 if tik else 36}px">
      <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:12px;border-bottom:3px solid {BLACK}">
        <div data-qa="text" style="font-family:M;font-size:22px;letter-spacing:3px;color:{BLACK};font-weight:700">HOLIDAY COVERAGE</div>
        <div data-qa="text" style="font-family:M;font-size:20px;color:#6B7079">RETAIL · DEC</div></div>
      {rows}
      <div style="display:flex;justify-content:space-between;align-items:center;padding-top:14px">
        <div data-qa="text" style="font-family:M;font-size:21px;color:#6B7079;white-space:nowrap">Plan built around your store</div>
        <div data-qa="text" style="font-family:M;font-size:21px;color:{BLACK};font-weight:700;letter-spacing:2px">✓ READY</div></div>
    </div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Holiday rush?<span class="a">Add coverage.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Busy stores need more coverage. We add<br>guards and cameras for the season.</div>
    {ticket}''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    bg = f'''<style>@font-face {{ font-family: M; src: url(file://{MONO}); }}
        body{{background:
        radial-gradient(900px 700px at 100% 0%, rgba(211,20,27,.20), rgba(211,20,27,0) 70%),
        radial-gradient(800px 600px at 0% 100%, rgba(255,255,255,.05), rgba(255,255,255,0) 70%), {BLACK} !important}}
        .photo{{display:none}}</style>'''
    html = S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>")


def training(size):
    tik = size == "tiktok"
    courses = [("Alberta Basic Security Training", "Online $199 · In-class $249 · Blended", True),
               ("First aid, CPR & AED", "Be ready to help on any shift", False),
               ("Baton & use-of-force", "Build skills for the job", False)]
    cards = "".join(f'''<div style="display:flex;align-items:center;gap:22px;background:{CHAR};border:2px solid {RED if hi else '#2B2D33'};border-radius:16px;padding:{22 if tik else 18}px 24px;margin-top:{16 if tik else 12}px">
        <div data-qa="text" style="font-family:H;font-size:34px;width:64px;height:64px;flex:none;background:{RED if hi else '#2B2D33'};border-radius:12px;display:flex;align-items:center;justify-content:center">{i+1}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:24px;color:{GREY};margin-top:4px;white-space:nowrap">{b}</div></div></div>'''
        for i, (a, b, hi) in enumerate(courses))
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Start with ABST.<span class="a">Keep building.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Courses for a career in security, from<br>a working security company.</div>
    <div style="margin:{22 if tik else 16}px 0 {40 if tik else 32}px">{cards}</div>
    ''' + S.footer('Enroll today', 'centralprotection.ca')
    side = "linear-gradient(90deg, rgba(12,12,14,.6), rgba(12,12,14,0) 55%)"
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.2) 9%, rgba(12,12,14,0) 20%, rgba(12,12,14,.2) 38%, {BLACK} 56%), {side}"
        return S.page(size, "cps-guard-cap-graded.jpg", 1150, "80% 0%", fade, inner, top=240)
    fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.35) 8%, rgba(12,12,14,0) 18%, rgba(12,12,14,.2) 34%, rgba(12,12,14,.85) 52%, {BLACK} 64%), {side}"
    return S.page(size, "cps-guard-cap-graded.jpg", 820, "82% 8%", fade, inner, top=70)


POSTS = [("CPS_13_business_holiday_rush", business), ("CPS_14_training_keep_building", training)]

if __name__ == "__main__":
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"/tmp/claude-0/{name}_{size}.html"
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
