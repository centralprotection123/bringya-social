"""MuffinPOS autoposter samples: 4 audiences x (feed 1080x1350, story 1080x1920). HTML/CSS -> Playwright, with QA."""
import os, json, shutil
from playwright.sync_api import sync_playwright

OUT = os.environ.get("MP_OUT", "/home/claude/work/samples/")
A = OUT + "assets/"
os.makedirs(A, exist_ok=True)
BK = os.environ.get("MP_BRAND", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand") + "/")
for f in os.listdir(BK):
    shutil.copy(BK + f, A + f)

FONT = "/usr/share/fonts/truetype/google-fonts/"
NAVY, GREEN, GREEN_L, LIME = "#0B1E40", "#1AA054", "#3CCD78", "#C5F27A"

BASE_CSS = f"""
@font-face {{ font-family: P; src: url(file://{FONT}Poppins-Regular.ttf); font-weight: 400; }}
@font-face {{ font-family: P; src: url(file://{FONT}Poppins-Medium.ttf); font-weight: 500; }}
@font-face {{ font-family: P; src: url(file://{FONT}Poppins-Bold.ttf); font-weight: 600; }}
@font-face {{ font-family: P; src: url(file://{FONT}Poppins-Bold.ttf); font-weight: 700; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: var(--H); overflow: hidden; }}
body {{ font-family: P; color: {NAVY}; position: relative; }}
.bg {{ position: absolute; inset: 0; z-index: 0; }}
.dots {{ position:absolute; inset:0; background-image: radial-gradient(rgba(11,30,64,.10) 1.6px, transparent 1.8px); background-size: 34px 34px;
        -webkit-mask-image: linear-gradient(#000, transparent 45%); }}
.col {{ position: absolute; left: 64px; right: 64px; top: var(--T); bottom: var(--B); display: flex; flex-direction: column; z-index: 1; }}
.header {{ display: flex; justify-content: space-between; align-items: center; height: 112px; flex: none; }}
.logo {{ background: #fff; border-radius: 26px; padding: 16px 26px; box-shadow: 0 8px 24px rgba(11,30,64,.12); display:flex; }}
.logo img {{ width: 200px; height: auto; display: block; }}
.tag {{ color: #fff; font-weight: 700; font-size: 24px; letter-spacing: 2.5px; padding: 14px 28px; border-radius: 40px; white-space: nowrap; }}
h1 {{ flex: none; font-weight: 700; font-size: var(--h1); line-height: 1.16; padding-bottom: 12px; text-align: center; margin-top: var(--gap1); letter-spacing: -1px; }}
h1 .a {{ color: var(--accent); display:block; }}
.sub {{ flex: none; font-weight: 500; font-size: 32px; line-height: 1.38; text-align: center; color: #34405A; margin-top: 22px; }}
.visual {{ flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center; gap: 28px; margin: var(--gap2) 0; }}
.footer {{ flex: none; height: 104px; background: {NAVY}; border-radius: 28px; display: flex; align-items: center; justify-content: space-between; padding: 0 16px 0 32px; }}
.footer .t {{ color: #fff; font-weight: 600; font-size: 30px; white-space: nowrap; }}
.footer .t b {{ color: {LIME}; font-weight: 700; }}
.btn {{ background: {GREEN}; color: #fff; font-weight: 700; font-size: 30px; padding: 18px 30px; border-radius: 22px; white-space: nowrap; }}
.card {{ background: #fff; border-radius: 28px; box-shadow: 0 18px 44px rgba(11,30,64,.14); }}
.chk {{ width: 40px; height: 40px; border-radius: 50%; background: {GREEN}; flex: none; position: relative; }}
.chk::after {{ content:''; position:absolute; left: 14px; top: 8px; width: 9px; height: 17px; border: solid #fff; border-width: 0 5px 5px 0; transform: rotate(45deg); }}
.x {{ width: 40px; height: 40px; border-radius: 50%; background: #E5484D; flex: none; position: relative; }}
.x::before, .x::after {{ content:''; position:absolute; left: 18px; top: 9px; width: 5px; height: 22px; background:#fff; border-radius:2px; transform: rotate(45deg); }}
.x::after {{ transform: rotate(-45deg); }}
.mon {{ background: #161B22; border-radius: 22px; padding: 46px 12px 12px; position: relative; box-shadow: 0 30px 60px rgba(11,30,64,.28); }}
.mon::before {{ content:''; position:absolute; left: 22px; top: 17px; width: 13px; height: 13px; border-radius: 50%; background:#FF5F57; box-shadow: 22px 0 #FEBC2E, 44px 0 #28C840; }}
.mon img {{ display:block; width: 100%; height: auto; border-radius: 10px; }}
"""


def footer():
    return f'''<div class="footer"><div class="t" data-qa="text">30-day free trial · <b>No card</b></div>
    <div class="btn" data-qa="text">muffinpos.com</div></div>'''


def header(tag, color):
    return f'''<div class="header"><div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
    <div class="tag" style="background:{color}" data-qa="text">{tag}</div></div>'''


def page(size, bg, accent, inner):
    H = 1350 if size == "feed" else 1920
    T, B = (64, 64) if size == "feed" else (262, 312)
    h1 = 84 if size == "feed" else 90
    vars_ = f"--H:{H}px;--T:{T}px;--B:{B}px;--h1:{h1}px;--accent:{accent};--gap1:{24 if size=="feed" else 56}px;--gap2:{30 if size=='feed' else 56}px"
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
    <body style="{vars_}"><div class="bg" style="background:{bg}"></div><div class="dots"></div>
    <div class="col">{inner}</div></body></html>'''


# ---------------- the four samples ----------------
def s_restaurant(size):
    story = size == "story"
    cards = "".join(f'''<div class="card" style="flex:1;display:flex;align-items:center;gap:14px;padding:18px 18px">
        <div class="chk"></div><div data-qa="text" style="font-weight:600;font-size:30px;line-height:1.2">{t}</div></div>'''
        for t in ["Sales saved", "Tickets fire", "Auto-sync"])
    mon_w = 880 if story else 720
    inner = header("RESTAURANTS & CAFÉS", GREEN) + f'''
    <h1 data-qa="text">Wi-Fi down?<span class="a">Keep selling.</span></h1>
    <div class="sub" data-qa="text">Sales, parked orders and kitchen tickets save<br>on the till, then sync when you're back online.</div>
    <div class="visual" style="flex-direction:column;gap:{30 if story else 24}px">
      <div class="mon" data-qa="mock" style="width:{mon_w}px"><img class="qa-img" src="file://{A}Screenshot_desktop_POS.png"></div>
      <div style="display:flex;gap:18px;width:100%">{cards}</div>
    </div>''' + footer()
    bg = "radial-gradient(circle at 85% 8%, #BFD7FF 0, transparent 40%), radial-gradient(circle at 5% 80%, #C8F1DA 0, transparent 40%), linear-gradient(#E6F0FF, #F7FAFF)"
    return page(size, bg, "#0E8444", inner)


def s_retail(size):
    story = size == "story"
    items = ["Barcode & SKU checkout", "Serial / IMEI captured at sale", "Stock counts & transfers",
             "Returns & exchanges", "Park & recall busy orders", "Keeps selling if Wi-Fi drops"]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:18px;padding:{16 if story else 11}px 0;border-bottom:2px dashed #DDE3EC">
        <div class="chk"></div><div data-qa="text" style="font-weight:500;font-size:31px;flex:1">{t}</div></div>''' for t in items)
    inner = header("RETAIL & MOBILE SHOPS", "#2563EB") + f'''
    <h1 data-qa="text">Boxing Day-ready?<span class="a">Run the checklist.</span></h1>
    <div class="sub" data-qa="text">Everything your counter needs for the<br>biggest sales day of the year.</div>
    <div class="visual">
      <div class="card" style="width:{800 if story else 760}px;padding:{40 if story else 30}px 46px {54 if story else 40}px;border-radius:24px 24px 6px 6px;position:relative">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:3px solid {NAVY}">
          <div data-qa="text" style="font-weight:700;font-size:32px">HOLIDAY CHECKLIST</div>
          <div data-qa="text" style="font-weight:600;font-size:30px;color:#2563EB">Dec 26</div></div>
        {rows}
        <div style="display:flex;justify-content:space-between;padding-top:16px">
          <div data-qa="text" style="font-weight:700;font-size:34px">TOTAL</div>
          <div data-qa="text" style="font-weight:700;font-size:34px;color:{GREEN}">READY ✓</div></div>
        <div style="position:absolute;left:0;right:0;bottom:-22px;height:24px;background:
          linear-gradient(135deg,#fff 12px,transparent 0) 0 0/24px 24px repeat-x, linear-gradient(225deg,#fff 12px,transparent 0) 0 0/24px 24px repeat-x"></div>
      </div>
    </div>''' + footer()
    bg = "radial-gradient(circle at 90% 6%, #C9DCFF 0, transparent 42%), radial-gradient(circle at 0% 90%, #FFE3C2 0, transparent 40%), linear-gradient(#EEF4FF, #FBFCFF)"
    return page(size, bg, "#1D4ED8", inner)


def s_pharmacy(size):
    story = size == "story"
    before = ["Expired packs on the shelf", "Manual expiry checks", "Guessing which lot to sell"]
    after = ["Earliest-expiring lot sold first", "Batch & expiry tracked", "Expiry reports in the portal"]

    def col(title, items, good):
        mark = '<div class="chk"></div>' if good else '<div class="x"></div>'
        li = "".join(f'''<div style="display:flex;gap:16px;align-items:flex-start;margin-top:{26 if story else 20}px">{mark}
            <div data-qa="text" style="font-size:30px;font-weight:500;line-height:1.25">{t}</div></div>''' for t in items)
        head = GREEN if good else "#E5484D"
        return f'''<div class="card" style="flex:1;padding:30px 30px {40 if story else 34}px;border-top:10px solid {head}">
            <div data-qa="text" style="font-weight:700;font-size:34px;color:{head}">{title}</div>{li}</div>'''
    inner = header("PHARMACIES", "#0D9488") + f'''
    <h1 data-qa="text">Expired stock?<span class="a">FEFO handles it.</span></h1>
    <div class="sub" data-qa="text">MuffinPOS picks the earliest-expiring lot<br>at checkout (FEFO), automatically.</div>
    <div class="visual" style="align-items:stretch">
      {col("Before", before, False)}{col("With MuffinPOS", after, True)}
    </div>''' + footer()
    bg = "radial-gradient(circle at 88% 6%, #B5EDE3 0, transparent 42%), radial-gradient(circle at 4% 88%, #CFE2FF 0, transparent 40%), linear-gradient(#E3F7F3, #F7FDFB)"
    return page(size, bg, "#0F766E", inner)


def s_salon(size):
    story = size == "story"
    appts = [("10:00", "Cut & style", "Room 1", True), ("11:30", "Colour", "Room 2", False), ("13:00", "Spa package", "Room 3", False)]
    rows = "".join(f'''<div style="display:flex;align-items:center;gap:18px;background:{'#FDECF5' if d else '#F5F6FA'};border-left:8px solid #DB2777;border-radius:16px;padding:16px 20px;margin-top:16px">
        <div style="width:120px"><div data-qa="text" style="font-weight:700;font-size:30px;color:#DB2777">{t}</div>
        <div data-qa="text" style="font-size:24px;color:#4B5568">{r}</div></div>
        <div data-qa="text" style="font-weight:600;font-size:30px;flex:1">{s}</div>{'<div class="chk"></div>' if d else ''}</div>''' for t, s, r, d in appts)
    steps = "".join(f'''<div style="display:flex;align-items:center;gap:18px;margin-top:{18 if story else 16}px">
        <div data-qa="text" style="width:60px;height:60px;border-radius:50%;background:#DB2777;color:#fff;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div data-qa="text" style="font-weight:600;font-size:30px;line-height:1.2">{t}</div></div>''' for n, t in
        [("1", "Book clients into rooms"), ("2", "Check in at the desk"), ("3", "Charge services + products")])
    wrap = "flex-direction:column;align-items:stretch;gap:20px" if story else "align-items:center"
    inner = header("SALONS & SPAS", "#DB2777") + f'''
    <h1 data-qa="text">Holiday bookings?<span class="a">All in one place.</span></h1>
    <div class="sub" data-qa="text">Appointments, service packages and retail<br>add-ons in one place, with loyalty on every visit.</div>
    <div class="visual" style="{wrap}">
      <div class="card" style="flex:{'none' if story else '1.15'};padding:28px 26px 30px">
        <div data-qa="text" style="font-weight:700;font-size:32px">Today's appointments</div>{rows}</div>
      <div style="flex:1;padding:0 6px;{'display:flex;gap:14px;flex:none' if story else ''}">{steps}</div>
    </div>''' + footer()
    bg = "radial-gradient(circle at 88% 6%, #FFC7E2 0, transparent 42%), radial-gradient(circle at 4% 90%, #E3D2FF 0, transparent 40%), linear-gradient(#FFF0F7, #FFFAFD)"
    return page(size, bg, "#BE185D", inner)


SAMPLES = [("01_restaurants_offline", s_restaurant), ("02_retail_boxing_day", s_retail),
           ("03_pharmacy_fefo", s_pharmacy), ("04_salon_bookings", s_salon)]

QA_JS = r"""
(story) => {
  const W = 1080, H = document.documentElement.clientHeight, errs = [];
  const els = [...document.querySelectorAll('[data-qa]')];
  const R = e => e.getBoundingClientRect();
  const inter = (a,b) => !(a.right<=b.left||b.right<=a.left||a.bottom<=b.top||b.bottom<=a.top);
  const texts = els.filter(e => e.dataset.qa==='text'), mocks = els.filter(e => e.dataset.qa==='mock');
  for (const e of els) {
    const r = R(e), n = (e.innerText||e.dataset.qa).slice(0,30);
    if (r.left < 60 || r.right > W-60 || r.top < 60 || r.bottom > H-60) errs.push('edge/offcanvas: '+n);
    if (story && (r.top < 250 || r.bottom > H-300)) errs.push('story UI zone: '+n);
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
    report = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in SAMPLES:
            for size, (w, h) in [("feed", (1080, 1350)), ("story", (1080, 1920))]:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                html = OUT + f"{name}_{size}.html"
                open(html, "w").write(fn(size))
                pg.goto("file://" + html)
                pg.wait_for_timeout(300)
                errs = pg.evaluate(QA_JS, size == "story")
                png = OUT + f"MuffinPOS_{name}_{size}_{w}x{h}.png"
                pg.screenshot(path=png)
                from PIL import Image
                Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92)
                os.remove(png)
                report[f"{name}_{size}"] = errs
                pg.close()
        b.close()
    print(json.dumps(report, indent=1))
