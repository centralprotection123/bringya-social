"""CPS posts for 2026-12-10: business (holiday shutdown, mobile patrol + daily reports; place/occasion photo)
and training (new year, new career; calendar infographic: exams every two weeks)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-10"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def business(size):
    tik = size == "tiktok"
    chips = "".join(f'<div class="chip" style="flex:none"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in ["Mobile patrol", "Varied routes", "Daily activity reports"])
    wrap = "display:flex;flex-direction:column;align-items:flex-start;gap:14px" if tik else "display:flex;gap:14px"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Closed for the holidays?<span class="a">We'll keep watch.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Mobile patrol for sites and buildings over<br>the break, with a 24/7/365 dispatch centre.</div>
    <div style="{wrap};margin:{34 if tik else 30}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.15) 10%, rgba(12,12,14,0) 22%, rgba(12,12,14,.2) 62%, {BLACK} 97%)"
        return S.page(size, "cps-patrol-suv-side.jpg", 520, "50% 60%", fade, inner, top=250)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.6) 0%, rgba(12,12,14,.05) 20%, rgba(12,12,14,0) 42%, rgba(12,12,14,.45) 70%, {BLACK} 96%)"
    return S.page(size, "cps-patrol-suv-side.jpg", 600, "50% 55%", fade, inner)


def training(size):
    tik = size == "tiktok"
    cell = 96 if tik else 98
    gap = 12
    def week(label, last):
        cells = "".join(
            f'<div style="width:{cell}px;height:{cell}px;border-radius:12px;flex:none;'
            + (f'background:{RED};display:flex;align-items:center;justify-content:center">'
               f'<div data-qa="text" style="font-family:H;font-size:28px;letter-spacing:1px;line-height:1.3">EXAM</div></div>'
               if (last and i == 6) else f'background:#202126;border:2px solid #2B2D33"></div>')
            for i in range(7))
        return f'''<div data-qa="text" style="font-weight:700;font-size:22px;letter-spacing:3px;color:{GREY};margin:{0 if label=='WEEK 1' else 18}px 0 10px">{label}</div>
        <div style="display:flex;gap:{gap}px">{cells}</div>'''
    cal = f'''<div style="background:{CHAR};border:2px solid #2B2D33;border-radius:18px;padding:26px 28px;margin:{34 if tik else 28}px 0 0;align-self:flex-start">
        {week('WEEK 1', False)}{week('WEEK 2', True)}</div>'''
    chips = "".join(f'<div class="chip" style="flex:none"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in [f'Online <span style="color:{RED}">$199</span>', f'In-class <span style="color:{RED}">$249</span>'])
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">New year.<span class="a">New career.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Take Alberta Basic Security Training, then<br>write the provincial exam at our testing<br>facility. Exams run every two weeks.</div>
    {cal}
    <div style="display:flex;gap:14px;margin:{30 if tik else 26}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + S.footer('Enroll today', 'centralprotection.ca')
    bg = f'''<style>body{{background:
        radial-gradient(900px 700px at 0% 0%, rgba(211,20,27,.24), rgba(211,20,27,0) 70%),
        radial-gradient(700px 600px at 100% 100%, rgba(211,20,27,.10), rgba(211,20,27,0) 70%), {BLACK} !important}}
        .photo{{display:none}}</style>'''
    html = S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>")


POSTS = [("CPS_07_business_holiday_patrol", business), ("CPS_08_training_new_year_career", training)]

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
