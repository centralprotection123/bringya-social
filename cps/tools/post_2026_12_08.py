"""CPS posts for 2026-12-08: business (one partner, human + infographic tiles) and training (learn your way, bold type + comparison cards)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-08"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR = S.RED, S.GREY, S.CHAR


def business(size):
    tik = size == "tiktok"
    tiles = [("Security guards", "Patrol, site &amp; event"),
             ("CCTV rental", "Cameras &amp; mobile units"),
             ("Live monitoring", "Eyes on your site")]
    if tik:
        tw = "".join(f'''<div style="display:flex;align-items:center;gap:16px;background:{CHAR};border:2px solid #2B2D33;border-left:6px solid {RED};border-radius:14px;padding:18px 22px">
        <div data-qa="text" style="font-weight:700;font-size:29px;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:25px;color:{GREY};white-space:nowrap">{b}</div></div>''' for a, b in tiles)
    else:
        tw = "".join(f'''<div style="flex:1;background:{CHAR};border:2px solid #2B2D33;border-top:6px solid {RED};border-radius:14px;padding:20px 20px">
        <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.15">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:23px;color:{GREY};margin-top:8px;line-height:1.25">{b}</div></div>''' for a, b in tiles)
    wrap = f'display:flex;flex-direction:column;gap:14px' if tik else 'display:flex;gap:14px'
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">One partner.<span class="a">Guards + tech.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">People on site and smart technology,<br>planned together by one team.</div>
    <div style="{wrap};margin:{34 if tik else 30}px 0 {40 if tik else 34}px">{tw}</div>
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    fade = f"linear-gradient(180deg, rgba(12,12,14,.6) 0%, rgba(12,12,14,0) 22%, rgba(12,12,14,0) 48%, {S.BLACK} 94%)"
    if tik:
        fade = f"linear-gradient(180deg, {S.BLACK} 0%, rgba(12,12,14,0) 12%, rgba(12,12,14,0) 50%, {S.BLACK} 92%)"
        return S.page(size, "cps-team-truck-garage.jpg", 580, "50% 36%", fade, inner, top=340)
    return S.page(size, "cps-team-truck-garage.jpg", 760, "50% 55%", fade, inner)


def training(size):
    tik = size == "tiktok"
    opts = [("Online", "$199", "7 narrated modules, videos and exercises, at your own pace"),
            ("In-class", "$249", "Learn in person with an instructor"),
            ("Blended", "", "Mix online and class time, with a weekend option")]
    cards = "".join(f'''<div style="display:flex;align-items:center;gap:22px;background:{CHAR};border:2px solid #2B2D33;border-radius:16px;padding:{24 if tik else 20}px 26px;margin-top:14px">
        <div style="width:{190 if tik else 200}px;flex:none"><div data-qa="text" style="font-family:H;font-size:{52 if tik else 50}px;line-height:1.3;padding-bottom:8px;text-transform:uppercase">{a}</div>
        {f'<div data-qa="text" style="font-weight:700;font-size:30px;color:{RED};margin-top:2px">{p}</div>' if p else ''}</div>
        <div data-qa="text" style="font-weight:500;font-size:{27 if tik else 26}px;line-height:1.3;color:#D9DCE1">{b}</div></div>''' for a, p, b in opts)
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:{1 if tik else 0.55}"></div>
    <div data-qa="text" style="font-weight:700;font-size:26px;letter-spacing:3px;color:{GREY};margin-bottom:18px">ALBERTA BASIC SECURITY TRAINING</div>
    <h1 data-qa="text">Your course.<span class="a">Your schedule.</span></h1>
    <div style="margin-top:{30 if tik else 26}px">{cards}</div>
    <div class="sub" data-qa="text" style="margin:{30 if tik else 26}px 0 {40 if tik else 32}px;font-size:28px">Then write the provincial exam at our testing<br>facility, held every two weeks.</div>
    <div style="flex:{0.6 if tik else 0.45}"></div>
    ''' + S.footer('Enroll today', 'centralprotection.ca')
    H = 1920 if tik else 1350
    bg = (f'''<style>body{{background:
        radial-gradient(900px 700px at 100% 0%, rgba(211,20,27,.28), rgba(211,20,27,0) 70%),
        radial-gradient(700px 600px at 0% 100%, rgba(211,20,27,.12), rgba(211,20,27,0) 70%),
        repeating-linear-gradient(135deg, rgba(255,255,255,.025) 0 2px, rgba(255,255,255,0) 2px 26px), {S.BLACK} !important}}
        .photo{{display:none}}</style>''')
    html = S.page(size, "cps-team-truck-garage.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>")


POSTS = [("CPS_03_business_one_partner", business), ("CPS_04_training_your_schedule", training)]

if __name__ == "__main__":
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"/tmp/{name}_{size}.html"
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
