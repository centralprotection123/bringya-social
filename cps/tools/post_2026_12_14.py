"""CPS posts for 2026-12-14: business (oil & gas / remote site security; place photo of CPS patrol SUV at an
oilfield + 3 chips) and training (holiday-break to-do sticky note; bold type + paper object, no photo)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-14"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def business(size):
    tik = size == "tiktok"
    chips = "".join(f'<div class="chip"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in ["Oil &amp; gas guards", "Mobile patrol", "Daily reports"])
    wrap = "flex-direction:column;align-items:flex-start;gap:14px" if tik else "gap:14px"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Remote site?<span class="a">We'll patrol it.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Oil &amp; gas and industrial site security,<br>backed by our 24/7/365 dispatch centre.</div>
    <div style="display:flex;{wrap};margin:{34 if tik else 28}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.6) 7%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 42%, rgba(12,12,14,.8) 58%, {BLACK} 68%)"
        return S.page(size, "cps-patrol-suv-oilfield.jpg", 1250, "72% 50%", fade, inner, top=120)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.6) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 48%, rgba(12,12,14,.8) 70%, {BLACK} 86%)"
    return S.page(size, "cps-patrol-suv-oilfield.jpg", 860, "60% 30%", fade, inner)


def training(size):
    tik = size == "tiktok"
    items = [(True, "Wrap the gifts"), (True, "Shovel the driveway"),
             (False, "Start Alberta Basic Security Training online")]
    rows = "".join(f'''<div style="display:flex;gap:22px;align-items:center;margin-top:{26 if tik else 22}px">
        <div style="flex:none;width:48px;height:48px;border:4px solid {'#8B8F96' if done else RED};border-radius:8px;display:flex;align-items:center;justify-content:center;
            font-weight:700;font-size:34px;color:#8B8F96">{'&#10003;' if done else ''}</div>
        <div data-qa="text" style="font-weight:{500 if done else 700};font-size:{31 if tik else 30}px;line-height:1.25;color:{'#7A7E86' if done else BLACK};
            {'text-decoration:line-through;' if done else ''}">{t}</div></div>''' for done, t in items)
    note = f'''<div data-qa="mock" style="position:relative;background:#F6F3EA;border-radius:6px;padding:{40 if tik else 34}px 40px {44 if tik else 38}px;
        transform:rotate(-1.6deg);box-shadow:0 30px 60px rgba(0,0,0,.55), 0 4px 10px rgba(0,0,0,.4);margin:{40 if tik else 30}px 6px 0">
        <div style="position:absolute;top:-16px;left:50%;width:150px;height:34px;margin-left:-75px;background:rgba(211,20,27,.85);transform:rotate(2deg)"></div>
        <div data-qa="text" style="font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}">HOLIDAY BREAK TO-DO</div>
        {rows}
        <div data-qa="text" style="font-weight:500;font-size:25px;color:#55585F;margin-top:{26 if tik else 22}px;padding-left:70px">7 narrated modules · videos · exercises</div>
      </div>'''
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Holiday break?<span class="a">Start your course.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Take ABST online, at your own pace,<br>then book your provincial exam.</div>
    {note}
    <div style="height:{48 if tik else 40}px"></div>
    ''' + S.footer('Online <span>$199</span> · In-class <span>$249</span>', 'Enroll today')
    bg = f'''<style>body{{background:
        radial-gradient(900px 700px at 100% 0%, rgba(211,20,27,.22), rgba(211,20,27,0) 70%),
        radial-gradient(700px 600px at 0% 100%, rgba(211,20,27,.10), rgba(211,20,27,0) 70%), {BLACK} !important}}
        .photo{{display:none}}</style>'''
    html = S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>")


POSTS = [("CPS_15_business_remote_site", business), ("CPS_16_training_holiday_break", training)]

if __name__ == "__main__":
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = os.environ.get("TMPD", "/tmp") + f"/{name}_{size}.html"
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
