"""CPS posts for 2027-01-02 (Saturday; offices reopen Mon Jan 4):
09:00 Access control for offices reopening (this-or-that poll tiles over a team photo band; also GBP)
18:00 Oil & gas site guards (statement + full-width photo band of the winter supervisor SUV + chips)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2027-01-02"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
BK = S.BK
P1 = "cps-team-four-arms-crossed.jpg"
P2 = "cps-patrol-suv-side.jpg"


def chips(items, row=False):
    d = "row;flex-wrap:wrap" if row else "column"
    return f'<div style="display:flex;flex-direction:{d};gap:14px;flex:none">' + "".join(
        f'<div class="chip" style="{"" if row else "align-self:flex-start"}"><span class="dot"></span><div data-qa="text">{t}</div></div>' for t in items) + "</div>"


def overline(t, size=24):
    return f'''<div data-qa="text" style="align-self:flex-start;font-weight:700;font-size:{size}px;letter-spacing:3px;color:#fff;text-transform:uppercase;
    border-left:6px solid {RED};padding:4px 0 4px 16px;white-space:nowrap;flex:none">{t}</div>'''


def poll(tik):
    w = 425 if tik else 460
    def tile(label, sub, on):
        bg = RED if on else "#fff"
        fg = "#fff" if on else BLACK
        sc = "rgba(255,255,255,.85)" if on else "#6B7079"
        mark = (f'<div data-qa="text" style="width:46px;height:46px;border-radius:50%;background:#fff;color:{RED};font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center">✓</div>' if on
                else f'<div style="width:46px;height:46px;border-radius:50%;border:3px solid #C9CDD3"></div>')
        return f'''<div style="background:{bg};border-radius:18px;padding:22px 24px;width:{w}px;flex:none;display:flex;flex-direction:column;gap:14px;box-shadow:0 24px 54px rgba(0,0,0,.55)">
          {mark}<div data-qa="text" style="font-family:H;font-size:{46 if tik else 44}px;line-height:1.1;padding-bottom:12px;margin-bottom:-12px;color:{fg};text-transform:uppercase;white-space:nowrap">{label}</div>
          <div data-qa="text" style="font-weight:600;font-size:{22 if tik else 21}px;line-height:1.3;color:{sc}">{sub}</div></div>'''
    vs = f'<div data-qa="text" style="font-family:H;font-size:34px;color:#fff;background:{BLACK};border:3px solid #2B2D33;border-radius:50%;width:66px;height:66px;display:flex;align-items:center;justify-content:center;flex:none;margin:0 -14px;z-index:3">OR</div>'
    return f'''<div style="display:flex;align-items:center;flex:none">{tile("Loose keys", "Hard to track<br>who has one", False)}{vs}{tile("Access control", "You decide who<br>gets in", True)}</div>'''


def access(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 104}px">Back Monday?<span class="a">Control the doors.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Access control and alarm systems for your<br>building, backed by 24/7/365 dispatch.</div>'''
    grade = '<style>body .photo { filter: saturate(.55) brightness(.9); }</style>'
    if tik:
        inner = grade + S.header("FOR OFFICES") + f'''<div style="flex:1"></div>
        <div style="margin-bottom:30px">{poll(True)}</div>
        <div style="margin-bottom:22px">{overline("Back to work · Jan 4")}</div>{h}{sub}<div style="height:34px"></div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 10%, rgba(12,12,14,0) 45%, rgba(12,12,14,.9) 70%, {BLACK} 80%)"
        return S.page(size, P1, 1000, "50% 20%", fade, inner, top=230)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 16%, rgba(12,12,14,0) 58%, rgba(12,12,14,.9) 86%, {BLACK} 100%)"
    inner = grade + S.header("FOR OFFICES") + f'''<div style="flex:1"></div>
    <div style="margin-bottom:34px">{poll(False)}</div>
    <div style="margin-bottom:20px">{overline("Back to work · Jan 4")}</div>{h}{sub}<div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P1, 720, "50% 30%", fade, inner)


def band(h, pos):
    return f'''<div data-qa="mock" style="height:{h}px;margin:0 -64px;flex:none;background:url(file://{BK}photos/{P2}) {pos}/cover;
      filter:saturate(.8) brightness(.95);border-top:6px solid {RED};position:relative"></div>'''


def oilgas(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 104}px">Oil &amp; gas site?<span class="a">Guards + patrol.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Guards for oil &amp; gas sites, mobile patrol<br>with varied routes and daily activity reports.</div>'''
    css = '<style>.photo{display:none}</style>'
    if tik:
        # TikTok: band may not reach into the right 140px zone for QA, so keep it inside the column with rounded corners
        b = f'''<div data-qa="mock" style="height:480px;flex:none;border-radius:18px;background:url(file://{BK}photos/{P2}) 30% 60%/cover;filter:saturate(.8) brightness(.95);border-bottom:6px solid {RED}"></div>'''
        inner = css + S.header("FOR OIL & GAS") + f'''<div style="height:40px"></div>{overline("Winter on site")}
        <div style="height:22px"></div>{h}{sub}<div style="height:34px"></div>{b}<div style="height:30px"></div>
        {chips(["Guards on site", "Mobile patrol", "Daily reports"], True)}<div style="flex:1;min-height:30px"></div>''' + S.footer_quote()
        return S.page(size, P2, 10, "50% 50%", "none", inner)
    inner = css + S.header("FOR OIL & GAS") + f'''<div style="height:40px"></div>{overline("Winter on site")}
    <div style="height:20px"></div>{h}{sub}<div style="height:30px"></div>
    <div style="margin:0 -64px;flex:none"><div style="height:420px;background:url(file://{BK}photos/{P2}) 40% 62%/cover;filter:saturate(.8) brightness(.95);border-top:6px solid {RED}"></div></div>
    <div style="height:26px"></div>{chips(["Guards on site", "Mobile patrol", "Daily reports"], True)}<div style="flex:1;min-height:30px"></div>''' + S.footer_quote()
    return S.page(size, P2, 10, "50% 50%", "none", inner)


POSTS = [("CPS_55_business_access_control_offices", access),
         ("CPS_56_business_oil_gas_guards", oilgas)]

if __name__ == "__main__":
    report_ = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"{TMP}/{name}_{size}.html"
                open(html, "w").write(fn(size))
                pg.goto("file://" + html)
                pg.wait_for_timeout(500)
                report_[f"{name}_{size}"] = pg.evaluate(S.QA_JS, size == "tiktok")
                png = OUT + f"{name}_{size}_{w}x{h}.png"
                pg.screenshot(path=png)
                Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92)
                os.remove(png)
                pg.close()
        b.close()
    print(json.dumps(report_, indent=1))
