"""CPS posts for 2026-12-28 (Monday, quiet week between Christmas and New Year):
09:00 Mobile surveillance units for off-grid construction sites (Q&A card; patrol SUV at a construction site; also GBP)
12:00 Weekly course post: ABST path to the provincial exam every 2 weeks (timeline steps; woman guard portrait)
18:00 Remote monitoring / virtual guarding after hours (ON-switch panel; team of five with radio and patrol truck)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples as S
from playwright.sync_api import sync_playwright
from PIL import Image

DAY = "2026-12-28"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "posts", DAY) + "/"
os.makedirs(OUT, exist_ok=True)
RED, GREY, CHAR, BLACK = S.RED, S.GREY, S.CHAR, S.BLACK
TMP = os.environ.get("TMPD", "/tmp")
P1 = "cps-patrol-suv-construction.jpg"
P2 = "cps-guard-woman-portrait-garage.jpg"
P3 = "cps-team-radio-truck.jpg"


def msu(size):
    tik = size == "tiktok"
    qa = [("Off-grid site?", "Solar-powered units"),
          ("Short winter days?", "Diesel generator backup"),
          ("Who's watching?", "Live camera monitoring")]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:{18 if tik else 15}px 0;{'' if i == 0 else 'border-top:2px solid #2B2D33;'}">
        <div data-qa="text" style="flex:none;width:52px;height:52px;border-radius:50%;background:{RED};font-family:H;font-size:30px;display:flex;align-items:center;justify-content:center">Q</div>
        <div><div data-qa="text" style="font-weight:600;font-size:{25 if tik else 23}px;color:{GREY};white-space:nowrap">{q}</div>
        <div data-qa="text" style="font-weight:700;font-size:{32 if tik else 30}px;white-space:nowrap;margin-top:2px">{a}</div></div></div>''' for i, (q, a) in enumerate(qa))
    card = f'''<div style="background:rgba(23,24,28,.94);border:2px solid #2B2D33;border-left:8px solid {RED};border-radius:16px;padding:{10 if tik else 8}px 30px;box-shadow:0 26px 60px rgba(0,0,0,.5)">
        <div data-qa="text" style="font-weight:700;font-size:19px;letter-spacing:3px;color:{RED};text-transform:uppercase;padding-top:14px">Mobile surveillance units</div>{rows}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{104 if tik else 108}px">Off-grid site?<span class="a">Still on camera.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:28px;font-size:30px">Mobile surveillance units for construction<br>sites without power, set up where you need them.</div>'''
    grade = '<style>body .photo { filter: saturate(.55) brightness(.9); }</style>'
    if tik:
        inner = grade + S.header("FOR CONSTRUCTION") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:32px 0 36px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, rgba(12,12,14,.35) 0%, rgba(12,12,14,0) 30%, rgba(12,12,14,0) 72%, {BLACK} 100%)"
        return S.page(size, P1, 700, "64% 62%", fade, inner, top=0)
    tiles = "".join(f'''<div style="flex:1;background:{CHAR};border:2px solid #2B2D33;border-top:6px solid {RED};border-radius:14px;padding:18px 20px 20px">
        <div data-qa="text" style="font-weight:600;font-size:21px;color:{GREY};white-space:nowrap">{q}</div>
        <div data-qa="text" style="font-weight:700;font-size:27px;line-height:1.2;margin-top:6px">{a}</div></div>''' for q, a in qa)
    inner = grade + S.header("FOR CONSTRUCTION") + f'''
    <div style="flex:1"></div>{h}
    <div data-qa="text" style="font-weight:700;font-size:19px;letter-spacing:3px;color:{RED};text-transform:uppercase;margin-top:34px">Mobile surveillance units</div>
    <div style="display:flex;gap:16px;margin:16px 0 30px">{tiles}</div>''' + S.footer_quote()
    fade = f"linear-gradient(180deg, rgba(12,12,14,.35) 0%, rgba(12,12,14,0) 30%, rgba(12,12,14,0) 74%, {BLACK} 100%)"
    return S.page(size, P1, 720, "64% 62%", fade, inner)


def course(size):
    tik = size == "tiktok"
    steps = [("Choose your format", "Online, in-class or blended"),
             ("Complete ABST", "Alberta Solicitor General accredited"),
             ("Write the provincial exam", "At our testing facility, every 2 weeks")]
    st = ""
    for i, (a, b) in enumerate(steps):
        last = i == len(steps) - 1
        st += f'''<div style="display:flex;gap:22px;position:relative">
          <div style="flex:none;width:56px;display:flex;flex-direction:column;align-items:center">
            <div data-qa="text" style="width:56px;height:56px;border-radius:50%;background:{RED if last else '#fff'};color:{'#fff' if last else BLACK};font-family:H;font-size:32px;display:flex;align-items:center;justify-content:center">{i + 1}</div>
            {'' if last else f'<div style="width:4px;flex:1;min-height:26px;background:repeating-linear-gradient(180deg,{RED} 0 10px,transparent 10px 18px)"></div>'}</div>
          <div style="padding-top:6px;padding-bottom:{0 if last else (24 if tik else 18)}px">
            <div data-qa="text" style="font-weight:700;font-size:{31 if tik else 29}px;white-space:nowrap">{a}</div>
            <div data-qa="text" style="font-weight:500;font-size:{23 if tik else 22}px;color:{GREY};margin-top:4px;white-space:nowrap">{b}</div></div></div>'''
    price = f'''<div style="display:flex;gap:14px">
        <div class="chip" style="flex:none"><span class="dot"></span><div data-qa="text">Online <span style="color:{RED}">$199</span></div></div>
        <div class="chip" style="flex:none"><span class="dot"></span><div data-qa="text">In-class <span style="color:{RED}">$249</span></div></div></div>'''
    h = f'''<h1 data-qa="text" style="font-size:{90 if tik else 104}px">Finish the course.<span class="a">Exams every 2 weeks.</span></h1>'''
    if tik:
        inner = S.header("SECURITY TRAINING") + f'''<div style="flex:1"></div>{h}
        <div style="margin:30px 0 30px">{st}</div>
        <div style="margin-bottom:36px">{price}</div>''' + S.footer('Enroll today')
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 14%, rgba(12,12,14,0) 50%, {BLACK} 92%)"
        return S.page(size, P2, 700, "50% 20%", fade, inner, top=150)
    # feed: portrait on the RIGHT, steps on the left over the dark side
    extra = f'''<style>body .photo {{ left: auto; width: 640px; }}
      body .photo::after {{ background: linear-gradient(90deg, {BLACK} 0%, rgba(12,12,14,0) 38%), linear-gradient(180deg, rgba(12,12,14,.3) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 62%, {BLACK} 96%); }}</style>'''
    inner = extra + S.header("SECURITY TRAINING") + f'''
    <div style="margin-top:70px;width:560px">{st}</div>
    <div style="flex:1"></div>{h}
    <div style="margin:28px 0 32px">{price}</div>''' + S.footer('Enroll today')
    return S.page(size, P2, 960, "50% 20%", "none", inner)


def monitor(size):
    tik = size == "tiktok"
    items = ["Remote camera monitoring", "Virtual guarding", "24/7/365 dispatch"]
    rows = "".join(f'''<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;padding:{18 if tik else 15}px 0;{'' if i == 0 else 'border-top:2px solid #E3E5E8;'}">
        <div data-qa="text" style="font-weight:700;font-size:{30 if tik else 28}px;color:{BLACK};white-space:nowrap">{t}</div>
        <div style="flex:none;display:flex;align-items:center;gap:12px">
          <div data-qa="text" style="font-weight:700;font-size:18px;letter-spacing:2px;color:{RED}">ON</div>
          <div style="width:78px;height:42px;border-radius:21px;background:{RED};position:relative">
            <div style="position:absolute;right:5px;top:5px;width:32px;height:32px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.3)"></div></div></div></div>''' for i, t in enumerate(items))
    card = f'''<div style="background:#fff;border-radius:18px;padding:{10 if tik else 8}px 30px;box-shadow:0 26px 60px rgba(0,0,0,.55)">
        <div data-qa="text" style="font-weight:700;font-size:19px;letter-spacing:3px;color:{GREY};text-transform:uppercase;padding-top:14px">After-hours coverage</div>{rows}</div>'''
    h = f'''<h1 data-qa="text" style="font-size:{100 if tik else 106}px">Lights out?<span class="a">Cameras watched.</span></h1>'''
    sub = '''<div class="sub" data-qa="text" style="margin-top:28px;font-size:30px">Remote monitoring and virtual guarding for<br>warehouses, yards and commercial sites.</div>'''
    if tik:
        inner = S.header("FOR BUSINESSES") + f'''<div style="flex:1"></div>{h}{sub}
        <div style="margin:32px 0 36px">{card}</div>''' + S.footer_quote()
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,.1) 10%, rgba(12,12,14,0) 28%, rgba(12,12,14,.25) 60%, {BLACK} 97%)"
        return S.page(size, P3, 680, "50% 30%", fade, inner, top=130)
    inner = S.header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>{h}
    <div style="margin:34px 0 30px;width:760px">{card}</div>''' + S.footer_quote()
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,0) 50%, rgba(12,12,14,.6) 80%, {BLACK} 98%)"
    return S.page(size, P3, 660, "50% 30%", fade, inner)


POSTS = [("CPS_44_business_mobile_surveillance_offgrid", msu),
         ("CPS_45_training_abst_exam_every_2_weeks", course),
         ("CPS_46_business_remote_monitoring_after_hours", monitor)]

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
