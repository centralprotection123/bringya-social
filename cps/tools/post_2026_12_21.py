"""CPS posts for 2026-12-21 (Monday, winter solstice), three posts:
09:00 business: fingerprinting + D&A testing for employers hiring in the new year
      (photo band behind two numbered service cards; team of four in a parkade; also GBP)
12:00 training (weekly): ABST online, 7 narrated modules at your own pace (module progress tracker; guard portrait)
18:00 business: access control + alarm systems on the longest night of the year
      (half photo + panel with a date badge; woman guard in a dim parkade)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-21"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")


def screening(size):
    tik = size == "tiktok"
    cards = [("01", "Fingerprinting", "Book a fingerprinting appointment"),
             ("02", "D&amp;A testing", "Drug &amp; alcohol testing for your team")]
    cw = "flex-direction:column;gap:16px" if tik else "gap:18px"
    cc = "".join(f'''<div style="flex:1;background:linear-gradient(160deg,#1F2026,#121317);border:2px solid #34363D;border-radius:22px;padding:24px 26px;box-shadow:0 20px 44px rgba(0,0,0,.55)">
        <div data-qa="text" style="font-family:H;font-size:54px;color:{RED};line-height:1.4;margin:-8px 0">{n}</div>
        <div data-qa="text" style="font-weight:700;font-size:{34 if tik else 32}px;margin-top:12px">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:{26 if tik else 24}px;color:{GREY};margin-top:6px;line-height:1.3">{b}</div></div>''' for n, a, b in cards)
    inner = S.header("FOR EMPLOYERS") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text" style="font-size:{104 if tik else 108}px">Hiring in January?<span class="a">Screening, sorted.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:26px;font-size:{30 if tik else 29}px">Fingerprinting and drug &amp; alcohol testing<br>from the team that already handles your security.</div>
    <div style="display:flex;{cw};margin:{32 if tik else 28}px 0 {38 if tik else 32}px">{cc}</div>''' + S.footer_quote()
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.15) 14%, rgba(12,12,14,0) 26%, rgba(12,12,14,.2) 46%, {BLACK} 70%)"
        return S.page(size, "cps-team-four-garage.jpg", 900, "50% 40%", fade, inner, top=180)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 42%, {BLACK} 82%)"
    return S.page(size, "cps-team-four-garage.jpg", 820, "50% 45%", fade, inner)


def training(size):
    tik = size == "tiktok"
    dots = "".join(f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:10px;position:relative;z-index:1">
        <div data-qa="text" style="width:{64 if tik else 62}px;height:{64 if tik else 62}px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:H;font-size:32px;
        {'background:' + RED + ';' if i < 3 else 'background:' + CHAR + ';border:2px solid #3A3C43;color:#C9CCD2;'}">{i + 1}</div></div>''' for i in range(7))
    tracker = f'''<div style="flex:none;background:linear-gradient(160deg,#1F2026,#121317);border:2px solid #34363D;border-radius:24px;padding:22px 24px 24px;box-shadow:0 20px 44px rgba(0,0,0,.55)">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
        <div data-qa="text" style="font-weight:700;font-size:21px;letter-spacing:3px;text-transform:uppercase;color:{GREY}">ABST online · 7 modules</div>
        <div data-qa="text" style="font-weight:700;font-size:21px;letter-spacing:2px;color:{RED}">YOUR PACE</div></div>
      <div style="position:relative;display:flex">
        <div style="position:absolute;left:7%;right:7%;top:{31 if tik else 30}px;height:4px;background:#3A3C43"></div>
        <div style="position:absolute;left:7%;width:30%;top:{31 if tik else 30}px;height:4px;background:{RED}"></div>
        {dots}</div></div>'''
    chips = "".join(f'<div class="chip" style="flex:none;padding:15px 18px"><span class="dot"></span><div data-qa="text" style="font-size:{26 if tik else 25}px">{t}</div></div>'
                    for t in [f"Online <span style='color:{RED}'>$199</span>", "Narrated videos + exercises", "Exams every 2 weeks"])
    wrap = "flex-direction:column;align-items:flex-start;gap:12px" if tik else "flex-wrap:wrap;gap:12px"
    inner = S.header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text" style="font-size:{108 if tik else 112}px">7 modules.<span class="a">Your pace.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:24px;font-size:{30 if tik else 29}px">Alberta Basic Security Training online:<br>start over the holidays, finish on your schedule.</div>
    <div style="margin-top:{30 if tik else 26}px">{tracker}</div>
    <div style="display:flex;{wrap};margin:{26 if tik else 22}px 0 {36 if tik else 30}px">{chips}</div>''' + S.footer('Enroll today')
    fade = f"linear-gradient(180deg, rgba(12,12,14,.5) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 36%, {BLACK} 70%), linear-gradient(90deg, rgba(12,12,14,.0) 40%, rgba(12,12,14,.45))"
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 13%, rgba(12,12,14,0) 30%, rgba(12,12,14,.6) 48%, {BLACK} 60%)"
        return S.page(size, "cps-guard-white-shirt-vest.jpg", 1150, "50% 12%", fade, inner, top=140)
    return S.page(size, "cps-guard-white-shirt-vest.jpg", 820, "50% 14%", fade, inner)


def access(size):
    tik = size == "tiktok"
    badge = f'''<div style="flex:none;display:inline-flex;align-items:stretch;border-radius:16px;overflow:hidden;box-shadow:0 16px 36px rgba(0,0,0,.5);align-self:flex-start">
      <div style="background:{RED};padding:12px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center">
        <div data-qa="text" style="font-weight:700;font-size:20px;letter-spacing:3px">DEC</div>
        <div data-qa="text" style="font-family:H;font-size:52px;line-height:1.4;margin:0 0 -8px">21</div></div>
      <div style="background:#fff;padding:12px 22px;display:flex;align-items:center">
        <div data-qa="text" style="color:{BLACK};font-weight:700;font-size:24px;letter-spacing:2px;text-transform:uppercase;line-height:1.25">Longest night<br>of the year</div></div></div>'''
    chips = "".join(f'<div class="chip" style="flex:none;padding:15px 18px"><span class="dot"></span><div data-qa="text" style="font-size:{26 if tik else 25}px">{t}</div></div>'
                    for t in ["Access control", "Alarm systems", "24/7/365 dispatch"])
    if tik:
        inner = S.header("FOR BUSINESSES") + f'''
        <div style="flex:1"></div>{badge}
        <h1 data-qa="text" style="font-size:104px;margin-top:30px">Longest night.<span class="a">Know who's in.</span></h1>
        <div class="sub" data-qa="text" style="margin-top:24px;font-size:30px">Access control and alarm systems for<br>commercial buildings and condos.</div>
        <div style="display:flex;flex-direction:column;align-items:flex-start;gap:12px;margin:30px 0 36px">{chips}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.15) 13%, rgba(12,12,14,0) 26%, rgba(12,12,14,.3) 42%, {BLACK} 60%)"
        return S.page(size, "cps-guard-woman-looking-garage.jpg", 1200, "50% 22%", fade, inner, top=120)
    # feed: text panel on the left, photo on the right
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="margin-top:60px">{badge}</div>
    <h1 data-qa="text" style="margin-top:30px;font-size:100px">Longest<br>night.<span class="a">Know<br>who's in.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px;font-size:29px;max-width:520px">Access control and alarm systems for commercial buildings and condos.</div>
    <div style="flex:1"></div>
    <div style="display:flex;gap:12px;margin:0 0 30px">{chips}</div>''' + S.footer_quote()
    html = S.page(size, "cps-guard-woman-looking-garage.jpg", 1120, "50% 18%", "none", inner)
    return html.replace("left: 0; right: 0; top: 0; background-size: cover;",
                        "left: 500px; right: 0; top: 0; background-size: cover;").replace(
        '<div class="photo"></div>',
        f'''<div class="photo"></div><div style="position:absolute;left:500px;top:0;width:580px;height:1120px;z-index:1;
        background:linear-gradient(90deg,{BLACK} 0%,rgba(12,12,14,.3) 24%,rgba(12,12,14,0) 48%),linear-gradient(180deg,rgba(12,12,14,0) 62%,{BLACK} 96%)"></div>''')


POSTS = [("CPS_29_business_screening_fingerprinting_da", screening),
         ("CPS_30_training_abst_online_modules", training),
         ("CPS_31_business_access_control_longest_night", access)]

if __name__ == "__main__":
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = f"{TMP}/{name}_{size}.html"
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
