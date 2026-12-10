"""CPS posts for 2026-12-11: business (skip the hiring: CPS handles recruiting, training, supervision, overtime;
human photo + checklist) and training (ABST myths vs facts; bold type cards, no photo)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-11"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def business(size):
    tik = size == "tiktok"
    items = ["Recruiting", "Training", "Supervision", "Overtime"]
    chips = "".join(f'<div class="chip" style="flex:none;width:{340 if tik else 300}px"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in items)
    grid = f"display:grid;grid-template-columns:repeat(2,max-content);gap:14px"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Need guards?<span class="a">Skip the hiring.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">We take care of the people side,<br>so you just get the coverage:</div>
    <div style="{grid};margin:{30 if tik else 26}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.75) 6%, rgba(12,12,14,.3) 14%, rgba(12,12,14,0) 24%, rgba(12,12,14,.35) 52%, {BLACK} 70%)"
        return S.page(size, "cps-guard-site-fence.jpg", 1200, "50% 0%", fade, inner, top=180)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 40%, rgba(12,12,14,.6) 66%, {BLACK} 90%)"
    return S.page(size, "cps-guard-site-fence.jpg", 820, "50% 8%", fade, inner)


def training(size):
    tik = size == "tiktok"
    pairs = [("You have to sit in a classroom.", "Take it online, in-class or blended."),
             ("Online means learning from a textbook.", "7 narrated modules with videos and exercises."),
             ("You'll wait ages to write the exam.", "Exams at our testing facility every 2 weeks.")]
    fs = 29
    cards = "".join(f'''<div style="background:{CHAR};border:2px solid #2B2D33;border-radius:16px;padding:{24 if tik else 20}px 26px;margin-top:{18 if tik else 14}px">
        <div style="display:flex;gap:16px;align-items:center">
          <div data-qa="text" style="flex:none;width:96px;font-weight:700;font-size:22px;letter-spacing:2.5px;color:{GREY}">MYTH</div>
          <div data-qa="text" style="font-weight:500;font-size:{fs}px;color:{GREY};text-decoration:line-through;text-decoration-color:rgba(211,20,27,.8);white-space:nowrap">{m}</div></div>
        <div style="display:flex;gap:16px;align-items:center;margin-top:12px">
          <div data-qa="text" style="flex:none;width:96px;font-weight:700;font-size:22px;letter-spacing:2.5px;color:{RED}">FACT</div>
          <div data-qa="text" style="font-weight:700;font-size:{fs}px;color:#fff;white-space:nowrap">{f}</div></div>
      </div>''' for m, f in pairs)
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Course myths.<span class="a">Here are the facts.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:30px">Alberta Basic Security Training with<br>Central Protection Services:</div>
    <div style="margin:{12 if tik else 8}px 0 {40 if tik else 32}px">{cards}</div>
    ''' + S.footer('Online <span>$199</span> · In-class <span>$249</span>', 'Enroll today')
    bg = f'''<style>body{{background:
        radial-gradient(900px 700px at 100% 0%, rgba(211,20,27,.22), rgba(211,20,27,0) 70%),
        radial-gradient(700px 600px at 0% 100%, rgba(211,20,27,.10), rgba(211,20,27,0) 70%), {BLACK} !important}}
        .photo{{display:none}}</style>'''
    html = S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>")


POSTS = [("CPS_09_business_skip_the_hiring", business), ("CPS_10_training_myths_facts", training)]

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
