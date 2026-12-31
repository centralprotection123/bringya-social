"""CPS posts for 2027-01-01 (Friday, New Year's Day):
09:00 CCTV rental for construction sites (rental-order ticket card; guard at a construction fence; also GBP)
18:00 Nursing & seniors homes: holiday visitors (visitor log card; woman guard at the patrol truck door)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2027-01-01"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
P1 = "cps-guard-site-fence.jpg"
P2 = "cps-guard-truck-door.jpg"


def chips(items, row=False):
    d = "row;flex-wrap:wrap" if row else "column"
    return f'<div style="display:flex;flex-direction:{d};gap:14px;flex:none">' + "".join(
        f'<div class="chip" style="{"" if row else "align-self:flex-start"}"><span class="dot"></span><div data-qa="text">{t}</div></div>' for t in items) + "</div>"


def overline(t, size=24):
    return f'''<div data-qa="text" style="align-self:flex-start;font-weight:700;font-size:{size}px;letter-spacing:3px;color:#fff;text-transform:uppercase;
    border-left:6px solid {RED};padding:4px 0 4px 16px;white-space:nowrap;flex:none">{t}</div>'''


def rental_card(tik):
    rows = [("01", "Cameras", "CCTV rental"), ("02", "Eyes on", "Live camera monitoring"), ("03", "Backup", "24/7/365 dispatch")]
    w = 600 if tik else 470
    rr = "".join(f'''<div style="display:flex;align-items:center;gap:16px;padding:14px 0;border-top:2px dashed #C9CDD3">
      <div data-qa="text" style="font-family:H;font-size:34px;color:{RED};width:44px;flex:none">{n}</div>
      <div style="display:flex;flex-direction:column;gap:2px"><div data-qa="text" style="font-weight:700;font-size:16px;letter-spacing:2.5px;color:#6B7079;text-transform:uppercase;white-space:nowrap">{a}</div>
      <div data-qa="text" style="font-weight:700;font-size:{29 if tik else 26}px;color:{BLACK};white-space:nowrap">{b}</div></div></div>''' for n, a, b in rows)
    return f'''<div style="background:#fff;border-radius:18px;width:{w}px;flex:none;box-shadow:0 24px 54px rgba(0,0,0,.6);overflow:hidden">
      <div style="background:{RED};padding:16px 26px;display:flex;justify-content:space-between;align-items:center">
        <div data-qa="text" style="font-weight:700;font-size:19px;letter-spacing:3px;color:#fff;white-space:nowrap">RENTAL ORDER</div>
        <div data-qa="text" style="font-weight:700;font-size:19px;letter-spacing:3px;color:#fff;white-space:nowrap">JAN 1 · 2027</div></div>
      <div style="padding:6px 26px 8px">{rr}</div></div>'''


def cctv(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 100}px">New site in 2027?<span class="a">Rent the cameras.</span></h1>'''
    sub = f'''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">CCTV rental for construction sites,<br>with live monitoring when you need it.</div>'''
    grade = '<style>body .photo { filter: saturate(.3) brightness(.95); }</style>'
    if tik:
        inner = grade + S.header("FOR CONSTRUCTION") + f'''<div style="flex:1"></div>
        <div style="margin-bottom:22px">{overline("January 1 · Happy New Year")}</div>{h}{sub}
        <div style="margin:30px 0 34px">{rental_card(True)}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 12%, rgba(12,12,14,0) 55%, rgba(12,12,14,.85) 82%, {BLACK} 97%)"
        return S.page(size, P1, 760, "50% 12%", fade, inner, top=250)
    # feed: photo on the right, ticket card overlapping on the left
    extra = f'<style>.photo {{ left: 400px !important; }}</style>'
    fade = f"linear-gradient(90deg, {BLACK} 0%, rgba(12,12,14,.2) 22%, rgba(12,12,14,0) 40%), linear-gradient(180deg, rgba(12,12,14,.0) 0%, rgba(12,12,14,0) 62%, rgba(12,12,14,.85) 86%, {BLACK} 100%)"
    inner = grade + extra + S.header("FOR CONSTRUCTION") + f'''<div style="margin-top:56px">{overline("January 1 · Happy New Year")}</div>
    <div style="margin-top:26px">{rental_card(False)}</div>
    <div style="flex:1"></div>{h}{sub}<div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P1, 900, "50% 8%", fade, inner)


def visitor_card(tik):
    rows = [("10:30", "Signed in"), ("12:15", "Signed in"), ("14:40", "Signed in")]
    w = 600 if tik else 470
    rr = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:14px 0;border-top:2px solid #E3E5E9">
      <div data-qa="text" style="font-weight:700;font-size:{24 if tik else 22}px;color:#6B7079;width:76px;flex:none">{t}</div>
      <div style="flex:1;display:flex;flex-direction:column;gap:8px"><div style="height:12px;border-radius:6px;background:#D7DAE0;width:88%"></div><div style="height:10px;border-radius:5px;background:#E8EAEE;width:56%"></div></div>
      <div data-qa="text" style="font-weight:700;font-size:15px;letter-spacing:2px;color:{RED};border:2.5px solid {RED};border-radius:6px;padding:5px 9px;transform:rotate(-5deg);white-space:nowrap;text-transform:uppercase">{s}</div></div>''' for t, s in rows)
    return f'''<div style="background:#fff;border-radius:18px;padding:22px 26px 8px;width:{w}px;flex:none;box-shadow:0 24px 54px rgba(0,0,0,.6)">
      <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:12px">
        <div data-qa="text" style="font-weight:700;font-size:19px;letter-spacing:3px;color:{BLACK};white-space:nowrap">VISITOR LOG</div>
        <div data-qa="text" style="font-weight:700;font-size:19px;letter-spacing:3px;color:{RED};white-space:nowrap">JAN 1</div></div>{rr}</div>'''


def carehome(size):
    tik = size == "tiktok"
    h = f'''<h1 data-qa="text" style="font-size:{96 if tik else 98}px">Holiday visitors?<span class="a">Calm at the door.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:22px;font-size:30px">Guards for nursing and seniors homes,<br>trained in communication and crisis response.</div>'''
    grade = '<style>body .photo { filter: saturate(.45) brightness(.9); }</style>'
    if tik:
        inner = grade + S.header("FOR CARE HOMES") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:30px 0 34px">{visitor_card(True)}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 12%, rgba(12,12,14,0) 55%, rgba(12,12,14,.85) 84%, {BLACK} 98%)"
        return S.page(size, P2, 640, "72% 30%", fade, inner, top=250)
    fade = f"linear-gradient(180deg, rgba(12,12,14,.45) 0%, rgba(12,12,14,0) 18%, rgba(12,12,14,0) 50%, rgba(12,12,14,.9) 84%, {BLACK} 100%)"
    inner = grade + S.header("FOR CARE HOMES") + f'''<div style="flex:1"></div>
    <div style="align-self:flex-end;margin-bottom:34px">{visitor_card(False)}</div>{h}{sub}<div style="height:30px"></div>''' + S.footer_quote()
    return S.page(size, P2, 800, "20% 30%", fade, inner)


POSTS = [("CPS_53_business_cctv_rental_construction", cctv),
         ("CPS_54_business_care_homes_visitors", carehome)]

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
