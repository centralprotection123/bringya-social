"""CPS posts for 2026-12-12 (Saturday): business (your site, your security plan: 4-step flow infographic, no photo)
and training (busy weekdays? blended option with weekends; human photo, graded portrait)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-12"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def business(size):
    tik = size == "tiktok"
    steps = [("1", "Tell us about your site", "Request a quote online or by phone"),
             ("2", "We assess the risks", "A 5-step risk assessment of your property"),
             ("3", "You get a custom plan", "The right mix of guards, patrol and cameras"),
             ("4", "Daily activity reports", "So you always know what happened")]
    gap = 26 if tik else 16
    rows = ""
    for i, (n, a, b) in enumerate(steps):
        line = (f'<div style="position:absolute;left:35px;top:72px;width:2px;height:{gap + 2}px;background:#3A3C44"></div>'
                if i < len(steps) - 1 else "")
        rows += f'''<div style="position:relative;display:flex;gap:22px;align-items:center;margin-top:{0 if i == 0 else gap}px">
          <div data-qa="text" style="font-family:H;font-size:40px;width:72px;height:72px;flex:none;background:{RED};border-radius:12px;display:flex;align-items:center;justify-content:center">{n}</div>
          <div><div data-qa="text" style="font-weight:700;font-size:31px;white-space:nowrap">{a}</div>
          <div data-qa="text" style="font-weight:500;font-size:25px;color:{GREY};margin-top:4px;white-space:nowrap">{b}</div></div>{line}</div>'''
    card = f'''<div style="background:{CHAR};border:2px solid #2B2D33;border-radius:18px;padding:{34 if tik else 26}px 30px;margin:{34 if tik else 26}px 0 {40 if tik else 32}px">{rows}</div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Your site.<span class="a">Your security plan.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">No two properties are the same, so we<br>build coverage around yours.</div>
    {card}''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    bg = f'''<style>body{{background:
        radial-gradient(900px 700px at 100% 0%, rgba(211,20,27,.22), rgba(211,20,27,0) 70%),
        radial-gradient(700px 600px at 0% 100%, rgba(211,20,27,.10), rgba(211,20,27,0) 70%), {BLACK} !important}}
        .photo{{display:none}}</style>'''
    html = S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>")


def training(size):
    tik = size == "tiktok"
    chips = "".join(f'<div class="chip" style="flex:none"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in [f'Online <span style="color:{RED}">$199</span>', f'In-class <span style="color:{RED}">$249</span>',
                              'Exams every 2 weeks'])
    wrap = "display:flex;flex-wrap:wrap;gap:14px;max-width:820px" if tik else "display:flex;gap:14px"
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Busy weekdays?<span class="a">Train on weekends.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Alberta Basic Security Training has a<br>blended option with weekend classes.<br>Or take it fully online or in-class.</div>
    <div style="{wrap};margin:{34 if tik else 28}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + S.footer('Enroll today', 'centralprotection.ca')
    side = "linear-gradient(90deg, rgba(12,12,14,.55), rgba(12,12,14,0) 50%)"
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.2) 9%, rgba(12,12,14,0) 20%, rgba(12,12,14,.25) 48%, {BLACK} 70%), {side}"
        return S.page(size, "cps-guard-smiling-graded.jpg", 1150, "72% 0%", fade, inner, top=170)
    fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.35) 8%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 42%, rgba(12,12,14,.7) 68%, {BLACK} 88%), {side}"
    return S.page(size, "cps-guard-smiling-graded.jpg", 830, "70% 10%", fade, inner, top=40)


POSTS = [("CPS_11_business_your_site_plan", business), ("CPS_12_training_weekend_classes", training)]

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
