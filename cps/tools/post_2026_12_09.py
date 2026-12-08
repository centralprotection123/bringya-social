"""CPS posts for 2026-12-09: business (mobile surveillance units, bold type + spec card, no photo)
and training (learn from a working security company, photo-led human)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-09"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def business(size):
    tik = size == "tiktok"
    specs = [("01", "Solar-powered", "A mobile unit placed where you need it"),
             ("02", "Diesel generator backup", "Backup power when daylight runs short"),
             ("03", "Add live monitoring", "Pair it with live camera monitoring")]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:24px;padding:{24 if tik else 20}px 0;{'' if i == 0 else 'border-top:2px solid #2B2D33'}">
        <div data-qa="text" style="font-family:H;font-size:44px;color:{RED};width:64px;flex:none;line-height:1.45;padding-bottom:6px">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:31px">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:25px;color:{GREY};margin-top:6px">{b}</div></div></div>'''
                   for i, (n, a, b) in enumerate(specs))
    card = f'''<div style="background:{CHAR};border:2px solid #2B2D33;border-left:8px solid {RED};border-radius:18px;padding:{14 if tik else 10}px 30px;margin:{36 if tik else 30}px 0 {40 if tik else 34}px">
        <div data-qa="text" style="font-weight:700;font-size:22px;letter-spacing:3px;color:{GREY};padding-top:16px">MOBILE SURVEILLANCE UNIT</div>{rows}</div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Short winter days?<span class="a">Backup power.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Mobile surveillance units for construction<br>sites, yards and lots.</div>
    {card}''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    bg = f'''<style>body{{background:
        radial-gradient(1000px 760px at 100% 0%, rgba(211,20,27,.26), rgba(211,20,27,0) 70%),
        repeating-linear-gradient(0deg, rgba(255,255,255,.03) 0 1px, rgba(255,255,255,0) 1px 54px),
        repeating-linear-gradient(90deg, rgba(255,255,255,.03) 0 1px, rgba(255,255,255,0) 1px 54px), {BLACK} !important}}
        .photo{{display:none}}</style>'''
    html = S.page(size, "cps-team-truck-garage.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>")


def training(size):
    tik = size == "tiktok"
    chips = "".join(f'<div class="chip" style="flex:none"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in [f'Online <span style="color:{RED}">$199</span>', f'In-class <span style="color:{RED}">$249</span>', 'Exams every 2 weeks'])
    wrap = "display:flex;flex-direction:column;align-items:flex-start;gap:14px" if tik else "display:flex;gap:14px"
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Learn from people<span class="a">who do the job.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Alberta Basic Security Training, taught by<br>a working security company in Edmonton.</div>
    <div style="{wrap};margin:{34 if tik else 30}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + S.footer('Enroll today', 'centralprotection.ca')
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.25) 16%, rgba(12,12,14,0) 30%, rgba(12,12,14,.2) 55%, {BLACK} 88%)"
        return S.page(size, "cps-guard-truck-door.jpg", 600, "70% 30%", fade, inner, top=290)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.65) 0%, rgba(12,12,14,.1) 22%, rgba(12,12,14,0) 45%, rgba(12,12,14,.35) 66%, {BLACK} 90%)"
    return S.page(size, "cps-guard-truck-door.jpg", 700, "60% 22%", fade, inner)


POSTS = [("CPS_05_business_surveillance_units", business), ("CPS_06_training_learn_from_pros", training)]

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
