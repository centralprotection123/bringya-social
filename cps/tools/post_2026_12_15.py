"""CPS posts for 2026-12-15 (Tuesday), two business posts:
09:00 condo & residential security (infographic checklist card, no photo; also GBP) and
18:00 fire watch (bold typography with oversized outline type, no photo)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-15"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def condo(size):
    tik = size == "tiktok"
    items = [("Licensed, insured & bonded guards", True),
             ("Daily activity reports for the board", True),
             ("Access control & security cameras", True),
             ("24/7/365 dispatch behind every shift", True),
             ("Hiring, training & overtime handled by us", True)]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:20px;padding:{17 if tik else 13}px 0;{'' if i == len(items)-1 else 'border-bottom:1px solid #2B2D33'}">
        <div style="width:44px;height:44px;flex:none;border-radius:10px;background:{RED};display:flex;align-items:center;justify-content:center">
          <svg width="24" height="24" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
        <div data-qa="text" style="font-weight:600;font-size:{28 if tik else 29}px;white-space:nowrap">{a}</div></div>'''
        for i, (a, _) in enumerate(items))
    card = f'''<div style="background:linear-gradient(180deg,#1C1D22,#141519);border:2px solid #2B2D33;border-radius:22px;padding:{26 if tik else 20}px 30px;
        box-shadow:0 30px 70px rgba(0,0,0,.5);margin:{34 if tik else 26}px 0 {40 if tik else 32}px">
      <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:12px;border-bottom:3px solid {RED}">
        <div data-qa="text" style="font-weight:700;font-size:22px;letter-spacing:3px;color:{GREY}">CONDO SECURITY CHECKLIST</div>
        <div data-qa="text" style="font-weight:700;font-size:22px;letter-spacing:2px;color:#fff">5 / 5</div></div>
      {rows}</div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Condo security,<span class="a">checked off.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Guards for condos and residential buildings,<br>with reports your board can count on.</div>
    {card}''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    grid = "repeating-linear-gradient(0deg, rgba(255,255,255,.025) 0 1px, transparent 1px 60px), repeating-linear-gradient(90deg, rgba(255,255,255,.025) 0 1px, transparent 1px 60px)"
    bg = f'''<style>body{{background:
        radial-gradient(900px 700px at 100% 0%, rgba(211,20,27,.22), rgba(211,20,27,0) 70%),
        {grid}, {BLACK} !important}} .photo{{display:none}}</style>'''
    return S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner).replace("</head>", bg + "</head>")


def firewatch(size):
    tik = size == "tiktok"
    chips = "".join(f'<div class="chip"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in ["Trained guards on site", "Daily activity reports", "24/7/365 dispatch"])
    chip_wrap = "flex-direction:column;align-items:flex-start;gap:14px"
    big = f'''<div style="position:absolute;left:56px;right:-400px;top:{600 if tik else 275}px;z-index:1;pointer-events:none;
        font-family:H;font-size:212px;line-height:.92;text-transform:uppercase;letter-spacing:4px;
        color:transparent;-webkit-text-stroke:3px rgba(211,20,27,.55);white-space:nowrap">FIRE WATCH</div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Fire system offline?<span class="a">Book a fire watch.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Our guards keep watch over your building<br>while repairs or upgrades are under way.</div>
    <div style="display:flex;{chip_wrap};margin:{34 if tik else 28}px 0 {40 if tik else 32}px">{chips}</div>
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    bg = f'''<style>body{{background:
        radial-gradient(1000px 800px at 50% {30 if tik else 20}%, rgba(211,20,27,.20), rgba(211,20,27,0) 70%),
        {BLACK} !important}} .photo{{display:none}}</style>'''
    html = S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner)
    return html.replace("</head>", bg + "</head>").replace('<div class="col">', big + '<div class="col">')


POSTS = [("CPS_17_business_condo_checklist", condo), ("CPS_18_business_fire_watch", firewatch)]

if __name__ == "__main__":
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"/tmp/claude-0/{name}_{size}.html"
                os.makedirs("/tmp/claude-0", exist_ok=True)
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
