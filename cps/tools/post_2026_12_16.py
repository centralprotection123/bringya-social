"""CPS posts for 2026-12-16 (Wednesday), two business posts:
09:00 construction site guards (human: real CPS guard portrait, photo-led + 3 chips; also GBP) and
18:00 live camera monitoring (infographic this-or-that comparison cards, no photo)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-16"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK


def construction(size):
    tik = size == "tiktok"
    chips = "".join(f'<div class="chip"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in ["Licensed, insured &amp; bonded", "Daily activity reports", "CCTV rental"])
    wrap = "flex-direction:column;align-items:flex-start;gap:14px"
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Building something?<span class="a">We'll guard it.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Construction site security guards, with<br>a daily activity report after every shift.</div>
    <div style="display:flex;{wrap};margin:{34 if tik else 28}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    side = "linear-gradient(90deg, rgba(12,12,14,.55), rgba(12,12,14,0) 45%)"
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.5) 6%, rgba(12,12,14,0) 16%, rgba(12,12,14,0) 40%, rgba(12,12,14,.85) 58%, {BLACK} 68%), {side}"
        return S.page(size, "cps-guard-portrait-vest.jpg", 1250, "50% 12%", fade, inner, top=120)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 42%, rgba(12,12,14,.85) 64%, {BLACK} 80%), {side}"
    return S.page(size, "cps-guard-portrait-vest.jpg", 980, "50% 14%", fade, inner)


def monitoring(size):
    tik = size == "tiktok"

    def card(title, line, hot):
        bd = RED if hot else "#2B2D33"
        bgc = "linear-gradient(180deg,#2A1012,#170A0C)" if hot else "linear-gradient(180deg,#1C1D22,#141519)"
        ic = (f'<svg width="26" height="26" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
              if hot else '<svg width="22" height="22" viewBox="0 0 24 24"><path d="M6 12h12" stroke="#8B8F96" stroke-width="3.2" stroke-linecap="round"/></svg>')
        return f'''<div style="flex:1;background:{bgc};border:2px solid {bd};border-radius:22px;padding:{30 if tik else 26}px 26px;
            box-shadow:0 30px 70px rgba(0,0,0,.45)">
          <div style="width:52px;height:52px;border-radius:12px;background:{RED if hot else '#24262C'};display:flex;align-items:center;justify-content:center">{ic}</div>
          <div data-qa="text" style="font-weight:700;font-size:{30 if tik else 31}px;line-height:1.2;margin-top:20px;color:{'#fff' if hot else '#B9BDC4'}">{title}</div>
          <div data-qa="text" style="font-weight:500;font-size:25px;line-height:1.35;margin-top:12px;color:{'#E4C9CA' if hot else GREY}">{line}</div></div>'''
    cards = f'''<div style="display:flex;{'flex-direction:column;' if tik else ''}gap:18px;margin:{34 if tik else 28}px 0 {40 if tik else 34}px">
      {card("Recorded only", "Footage gets reviewed<br>after the fact.", False)}
      {card("Live camera monitoring", "Your cameras watched live,<br>plus 24/7/365 dispatch.", True)}</div>'''
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Don't just record.<span class="a">Watch it live.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Live camera monitoring and remote<br>monitoring for your property.</div>
    {cards}''' + S.footer('Get a quote · <span>1-888-401-9555</span>')
    bg = f'''<style>body{{background:
        radial-gradient(900px 700px at 0% 0%, rgba(211,20,27,.20), rgba(211,20,27,0) 70%),
        radial-gradient(700px 600px at 100% 100%, rgba(211,20,27,.10), rgba(211,20,27,0) 70%), {BLACK} !important}}
        .photo{{display:none}}</style>'''
    return S.page(size, "cps-guard-truck-door.jpg", 10, "50% 50%", "none", inner).replace("</head>", bg + "</head>")


POSTS = [("CPS_19_business_construction_guards", construction), ("CPS_20_business_live_monitoring", monitoring)]

if __name__ == "__main__":
    report = {}
    tmp = os.environ.get("TMPD", "/tmp")
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"{tmp}/{name}_{size}.html"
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
