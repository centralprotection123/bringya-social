"""Central Protection Services samples: 2 audiences x (feed 1080x1350 for FB/IG/LinkedIn, tiktok 1080x1920).
HTML/CSS -> Playwright at scale 1, with QA."""
import os, json
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
BK = os.path.join(HERE, "..", "brand") + "/"
OUT = os.environ.get("CPS_OUT", "/home/claude/cps/samples/")
os.makedirs(OUT, exist_ok=True)

GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
INTER = "/usr/share/fonts/opentype/inter/"
BLACK, CHAR, RED, GREY = "#0C0C0E", "#17181C", "#D3141B", "#9AA0A8"

BASE_CSS = f"""
@font-face {{ font-family: H; src: url(file://{GF}anton/Anton-Regular.ttf); }}
@font-face {{ font-family: B; src: url(file://{INTER}Inter-Regular.otf); font-weight: 400; }}
@font-face {{ font-family: B; src: url(file://{INTER}Inter-Medium.otf); font-weight: 500; }}
@font-face {{ font-family: B; src: url(file://{INTER}Inter-SemiBold.otf); font-weight: 600; }}
@font-face {{ font-family: B; src: url(file://{INTER}Inter-Bold.otf); font-weight: 700; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: var(--H); overflow: hidden; background: {BLACK}; }}
body {{ font-family: B; color: #fff; position: relative; }}
.photo {{ position: absolute; left: 0; right: 0; top: 0; background-size: cover; z-index: 0; }}
.photo::after {{ content: ''; position: absolute; inset: 0; }}
.col {{ position: absolute; left: 64px; right: var(--R); top: var(--T); bottom: var(--B); display: flex; flex-direction: column; z-index: 2; }}
.header {{ display: flex; justify-content: space-between; align-items: flex-start; flex: none; }}
.logo {{ background: #fff; border-radius: 18px; padding: 10px 12px; box-shadow: 0 10px 30px rgba(0,0,0,.35); display: flex; }}
.logo img {{ width: 118px; height: auto; display: block; }}
.tag {{ background: {RED}; color: #fff; font-weight: 700; font-size: 24px; letter-spacing: 2.5px; padding: 14px 26px; border-radius: 10px; white-space: nowrap; margin-top: 4px; }}
h1 {{ font-family: H; font-weight: 400; font-size: var(--h1); line-height: 1.05; padding-bottom: 30px; margin-bottom: -22px; letter-spacing: 1px; text-transform: uppercase; flex: none; }}
h1 .a {{ color: {RED}; display: block; }}
.sub {{ font-weight: 500; font-size: 32px; line-height: 1.38; color: #D9DCE1; flex: none; }}
.footer {{ flex: none; height: 108px; background: #fff; border-radius: 18px; display: flex; align-items: center; justify-content: space-between; padding: 0 14px 0 32px; }}
.footer .t {{ color: {BLACK}; font-weight: 700; font-size: 30px; white-space: nowrap; }}
.footer .t span {{ color: {RED}; }}
.btn {{ background: {RED}; color: #fff; font-weight: 700; font-size: 30px; padding: 20px 28px; border-radius: 12px; white-space: nowrap; }}
.chip {{ display: flex; align-items: center; gap: 14px; background: {CHAR}; border: 2px solid #2B2D33; border-radius: 14px; padding: 18px 20px; }}
.dot {{ width: 14px; height: 14px; background: {RED}; transform: rotate(45deg); flex: none; }}
.chip div {{ font-weight: 600; font-size: 28px; white-space: nowrap; }}
"""


def header(tag):
    return f'''<div class="header"><div class="logo" data-qa="mock"><img class="qa-img" src="file://{BK}cps-logo.png"></div>
    <div class="tag" data-qa="text">{tag}</div></div>'''


PHONES = "587-401-3838 · 1-888-401-9555"  # owner, Dec 18: BOTH numbers on every business footer


def footer_quote(btn="centralprotection.ca"):
    """Business footer: 'Get a quote' + BOTH phone numbers + website button."""
    return f'''<div class="footer"><div data-qa="text" style="display:flex;flex-direction:column;line-height:1.15">
    <span style="color:#0C0C0E;font-weight:600;font-size:22px;letter-spacing:1px;text-transform:uppercase">Get a quote</span>
    <span style="color:#D3141B;font-weight:700;font-size:28px;white-space:nowrap">{PHONES}</span></div>
    <div class="btn" data-qa="text" style="font-size:27px;padding:18px 22px">{btn}</div></div>'''


def footer(left, btn="centralprotection.ca"):
    # Any quote footer automatically gets both numbers (587-401-3838 and 1-888-401-9555).
    if "1-888-401-9555" in left or "587-401-3838" in left or "Get a quote" in left:
        return footer_quote(btn)
    return f'''<div class="footer"><div class="t" data-qa="text">{left}</div><div class="btn" data-qa="text">{btn}</div></div>'''


def page(size, photo, photo_h, pos, fade, inner, top=0):
    tik = size == "tiktok"
    H = 1920 if tik else 1350
    T, B, R = (262, 312, 140) if tik else (60, 60, 64)
    h1 = 100 if tik else 112
    v = f"--H:{H}px;--T:{T}px;--B:{B}px;--R:{R}px;--h1:{h1}px"
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}
    .photo {{ top: {top}px; height: {photo_h}px; background-image: url(file://{BK}photos/{photo}); background-position: {pos}; }}
    .photo::after {{ background: {fade}; }}</style></head>
    <body style="{v}"><div class="photo"></div><div class="col">{inner}</div></body></html>'''


# ---------- Sample 1: Businesses · winter nights · human/place photo ----------
def s_business(size):
    tik = size == "tiktok"
    chips = "".join(f'<div class="chip"><span class="dot"></span><div data-qa="text">{t}</div></div>'
                    for t in ["24/7/365 dispatch", "Mobile patrol", "Daily reports"])
    chip_wrap = "flex-direction:column;align-items:flex-start;gap:14px" if tik else "gap:14px"
    inner = header("FOR BUSINESSES") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Long winter nights.<span class="a">We're on watch.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:22px">Dispatch that never sleeps, patrols that vary<br>their routes, and a daily activity report<br>for every site.</div>
    <div style="display:flex;{chip_wrap};margin:{34 if tik else 30}px 0 {40 if tik else 34}px">{chips}</div>
    ''' + footer('Get a quote · <span>1-888-401-9555</span>')
    fade = f"linear-gradient(180deg, rgba(12,12,14,.55) 0%, rgba(12,12,14,0) 24%, rgba(12,12,14,0) 50%, {BLACK} 96%)"
    return page(size, "cps-patrol-suv-winter.jpg", 1000 if tik else 760, "48% 40%", fade, inner)


# ---------- Sample 2: Training · career steps · infographic + human ----------
def s_training(size):
    tik = size == "tiktok"
    steps = [("1", "Take the course", "Online, in-class or blended"),
             ("2", "Write the provincial exam", "At our testing facility, every 2 weeks"),
             ("3", "Apply for your licence", "Alberta security worker licence")]
    st = "".join(f'''<div style="display:flex;gap:20px;align-items:center;margin-top:{22 if tik else 18}px">
        <div data-qa="text" style="font-family:H;font-size:46px;width:72px;height:72px;flex:none;background:{RED};border-radius:12px;display:flex;align-items:center;justify-content:center">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:31px">{a}</div>
        <div data-qa="text" style="font-weight:500;font-size:25px;color:{GREY};margin-top:4px">{b}</div></div></div>''' for n, a, b in steps)
    price = f'''<div style="display:flex;gap:14px;margin-top:{34 if tik else 28}px;margin-bottom:{40 if tik else 32}px">
        <div class="chip" style="flex:none"><div data-qa="text">Online <span style="color:{RED}">$199</span></div></div>
        <div class="chip" style="flex:none"><div data-qa="text">In-class <span style="color:{RED}">$249</span></div></div></div>'''
    inner = header("SECURITY TRAINING") + f'''
    <div style="flex:1"></div>
    <h1 data-qa="text">Start your<span class="a">security career.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:26px">Alberta Basic Security Training, taught<br>by a working security company.</div>
    <div>{st}</div>{price}''' + footer('Enroll today', 'centralprotection.ca')
    fade = f"linear-gradient(180deg, rgba(12,12,14,.5) 0%, rgba(12,12,14,0) 20%, rgba(12,12,14,.15) 40%, {BLACK} 78%), linear-gradient(90deg, rgba(12,12,14,.35), rgba(12,12,14,0) 55%)"
    if tik:
        fade = f"linear-gradient(180deg, {BLACK} 0%, rgba(12,12,14,0) 14%, rgba(12,12,14,.1) 36%, rgba(12,12,14,.88) 60%, {BLACK} 72%), linear-gradient(90deg, rgba(12,12,14,.35), rgba(12,12,14,0) 55%)"
    return page(size, "cps-guard-portrait-vest.jpg", 1150 if tik else 860, "50% 18%", fade, inner, top=170 if tik else 0)


SAMPLES = [("01_business_winter_watch", s_business), ("02_training_career_steps", s_training)]

QA_JS = r"""
(tik) => {
  const W = 1080, H = document.documentElement.clientHeight, errs = [];
  const els = [...document.querySelectorAll('[data-qa]')];
  const R = e => e.getBoundingClientRect();
  const inter = (a,b) => !(a.right<=b.left||b.right<=a.left||a.bottom<=b.top||b.bottom<=a.top);
  const texts = els.filter(e => e.dataset.qa==='text'), mocks = els.filter(e => e.dataset.qa==='mock');
  for (const e of els) {
    const r = R(e), n = (e.innerText||e.dataset.qa).slice(0,30);
    if (r.left < 60 || r.right > W-60 || r.top < 60 || r.bottom > H-60) errs.push('edge/offcanvas: '+n);
    if (tik && (r.top < 250 || r.bottom > H-300 || r.right > W-140)) errs.push('tiktok UI zone: '+n);
  }
  for (const e of texts) if (e.scrollWidth > e.clientWidth+3 || e.scrollHeight > e.clientHeight+3) errs.push('clipped: '+e.innerText.slice(0,30));
  for (let i=0;i<texts.length;i++) for (let j=i+1;j<texts.length;j++) {
    const a=texts[i], b=texts[j]; if (a.contains(b)||b.contains(a)) continue;
    if (inter(R(a),R(b))) errs.push('text overlap: '+a.innerText.slice(0,20)+' / '+b.innerText.slice(0,20));
  }
  for (const t of texts) for (const m of mocks) if (!m.contains(t) && inter(R(t),R(m))) errs.push('text over mock: '+t.innerText.slice(0,20));
  for (const img of document.querySelectorAll('img.qa-img')) {
    const r = R(img), nat = img.naturalWidth/img.naturalHeight, ren = r.width/r.height;
    if (!img.naturalWidth || Math.abs(nat-ren)/nat > 0.01) errs.push('img ratio: '+img.src.split('/').pop());
  }
  return errs;
}
"""

if __name__ == "__main__":
    from PIL import Image
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in SAMPLES:
            for size, (w, h) in [("feed", (1080, 1350)), ("tiktok", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = OUT + f"{name}_{size}.html"
                open(html, "w").write(fn(size))
                pg.goto("file://" + html)
                pg.wait_for_timeout(400)
                report[f"{name}_{size}"] = pg.evaluate(QA_JS, size == "tiktok")
                png = OUT + f"CPS_{name}_{size}_{w}x{h}.png"
                pg.screenshot(path=png)
                Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92)
                os.remove(png)
                pg.close()
        b.close()
    print(json.dumps(report, indent=1))
