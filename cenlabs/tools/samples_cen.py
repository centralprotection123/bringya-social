"""Central Laboratories design system + 4 samples. feed 1080x1350 (FB/IG/LinkedIn), tiktok 1080x1920.
Photos live in ../../brand/photos/cenlabs-*.jpg (the photo workflow writes there)."""
import os, sys, json
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + "/../..")
sys.path.insert(0, ROOT + "/cps/tools")
from samples import QA_JS  # same layout QA as the other brands
OUT = os.environ.get("CEN_OUT", "/home/claude/cenlabs_out/"); os.makedirs(OUT, exist_ok=True)
LOGO = f"file://{ROOT}/cenlabs/brand/cenlabs-logo.png"; PH = f"file://{ROOT}/brand/photos/"
F = "/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf"
NAVY, DEEP, BLUE, INK, SKY = "#39395F", "#23233F", "#469BD2", "#1B6CA3", "#EAF4FB"
CSS = f"""
@font-face {{ font-family:D; src:url("file://{F}"); font-weight:100 1000; }}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:var(--H);overflow:hidden;font-family:D;color:{DEEP};position:relative;background:#fff}}
.photo{{position:absolute;background-size:cover}}
.col{{position:absolute;left:64px;right:var(--R);top:var(--T);bottom:var(--B);display:flex;flex-direction:column;z-index:3}}
.hd{{display:flex;justify-content:space-between;align-items:center;flex:none}}
.logo{{background:#fff;border-radius:18px;padding:18px 22px;box-shadow:0 8px 28px rgba(35,35,63,.16)}}
.logo img{{width:290px;height:auto;display:block}}
.tag{{background:{NAVY};color:#fff;font-weight:700;font-size:25px;padding:15px 26px;border-radius:99px;white-space:nowrap}}
h1{{font-weight:900;letter-spacing:-2.5px;line-height:1.02;font-size:var(--h1);padding-bottom:12px;flex:none}}
.sub{{font-weight:500;font-size:33px;line-height:1.36;flex:none}}
.ft{{flex:none;background:{DEEP};border-radius:22px;display:flex;justify-content:space-between;align-items:center;padding:20px 22px 20px 32px;color:#fff}}
.ft .c{{font-weight:600;font-size:27px;line-height:1.4;white-space:nowrap}} .ft .c b{{font-weight:800}}
.btn{{background:#fff;color:{DEEP};font-weight:800;font-size:31px;padding:20px 28px;border-radius:14px;white-space:nowrap}}
.sp{{flex:1}}
"""
def header(tag, style=""):
    return f'<div class="hd"><div class="logo" data-qa="mock"><img class="qa-img" src="{LOGO}"></div><div class="tag" style="{style}" data-qa="text">{tag}</div></div>'
def footer(style="", btn=""):
    return f'<div class="ft" style="{style}"><div class="c" data-qa="text">Edmonton <b>780-752-0248</b><br>Calgary <b>403-910-0668</b></div><div class="btn" style="{btn}" data-qa="text">cenlabs.ca</div></div>'
def page(size, back, inner, h1=(104, 104), extra=""):
    t = size == "tiktok"; T, B, R = (262, 312, 144) if t else (62, 62, 64)
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}{extra}</style><body style="--H:{1920 if t else 1350}px;--T:{T}px;--B:{B}px;--R:{R}px;--h1:{h1[t]}px">{back}<div class="col">{inner}</div></body>'

def da(size):
    t = size == "tiktok"
    rows = "".join(f'<div style="display:flex;align-items:center;gap:26px;padding:{24 if t else 17}px 0;border-top:2px solid rgba(255,255,255,.16)"><div style="width:16px;height:16px;border-radius:50%;background:{BLUE};flex:none"></div><div data-qa="text" style="color:#fff;font-weight:800;font-size:37px;width:{370 if t else 400}px;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:30px;color:#CFE3F1;white-space:nowrap">{b}</div></div>'
        for a, b in [("Pre-employment", "Before day one"), ("Random", "Through the year"), ("Post-incident", "After something happens"), ("Reasonable cause", "When signs show"), ("Return to duty", "Before going back")])
    back = f'<div style="position:absolute;inset:0;background:{DEEP}"></div><div style="position:absolute;right:-260px;top:{120 if t else -120}px;width:760px;height:760px;background:{NAVY};border-radius:110px;transform:rotate(45deg)"></div>'
    inner = header("Employers", f"background:{BLUE};color:{DEEP}") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff">Five times to test<br><span style="color:#7CC0EA">for drugs and alcohol</span></h1>
    <div style="margin-top:{44 if t else 28}px">{rows}</div>
    <div class="sub" data-qa="text" style="color:#fff;margin:{36 if t else 24}px 0 {44 if t else 30}px">One Alberta lab for every one of them,<br>at our lab or at your work site.</div>''' + footer(f"background:{NAVY}")
    return page(size, back, inner, (88, 82))

def mask(size):
    t = size == "tiktok"
    ph = 1110 if t else 770
    back = f'<div style="position:absolute;inset:0;background:{SKY}"></div><div class="photo" style="left:0;right:0;top:{410 if t else 0}px;height:{ph-(410 if t else 0)}px;background-image:url({PH}cenlabs-worker-woman-n95.jpg);background-position:50% 0"></div><div style="position:absolute;left:0;right:0;top:{ph-70}px;bottom:0;background:#fff;border-radius:56px 56px 0 0"></div>'
    chips = "".join(f'<div data-qa="text" style="background:{SKY};color:{DEEP};font-weight:700;font-size:29px;padding:16px 24px;border-radius:14px;white-space:nowrap">{c}</div>' for c in ["New mask model", "Weight change", "Dental work"])
    inner = header("Mask fit testing") + f'''<div class="sp"></div>
    <h1 data-qa="text">Your mask only works<br><span style="color:{INK}">if it seals.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:14px">Alberta requires a fit test every two years.<br>Retest sooner after changes like these:</div>
    <div style="display:flex;gap:14px;flex-wrap:wrap;margin:24px 0 {40 if t else 32}px">{chips}</div>''' + footer()
    return page(size, back, inner, (86, 80))

def asb(size):
    t = size == "tiktok"
    ph = 900 if t else 700
    back = f'<div style="position:absolute;inset:0;background:{SKY}"></div><div class="photo" style="left:0;right:0;top:0;height:{ph}px;background-image:linear-gradient(180deg,rgba(234,244,251,0) 62%,{SKY} 100%),url({PH}cenlabs-microscope-gloves-slide.jpg);background-position:0 0,60% 50%"></div>'
    st = "".join(f'<div style="flex:1;background:#fff;border-radius:20px;padding:24px 24px 26px;box-shadow:0 8px 26px rgba(35,35,63,.08)"><div data-qa="text" style="font-weight:900;font-size:44px;color:{INK}">{n}</div><div data-qa="text" style="font-weight:800;font-size:31px;margin-top:4px;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:30px;line-height:1.25;margin-top:6px">{b}</div></div>'
        for n, a, b in [(1, "Collect", "Trained staff take samples"), (2, "Analyze", "Checked by microscope"), (3, "Report", "Type, amount, next steps")])
    inner = header("Asbestos testing") + f'''<div class="sp"></div>
    <h1 data-qa="text">Built before 1990?<br><span style="color:{INK}">Test before you cut.</span></h1>
    <div class="sub" data-qa="text" style="margin-top:14px">Renovating can release asbestos fibres.<br>Find out what is in the material first.</div>
    <div style="display:flex;gap:16px;margin:30px 0 {40 if t else 30}px">{st}</div>''' + footer()
    return page(size, back, inner, (100, 86))

def cpr(size):
    t = size == "tiktok"
    back = f'<div class="photo" style="inset:0;background-image:url({PH}cenlabs-cpr-hands.jpg);background-size:{1300 if t else 1080}px auto;background-position:{"70% 0" if t else "0 -190px"}"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(35,35,63,.25) 0%,rgba(35,35,63,0) 25%,rgba(35,35,63,0) {40 if t else 38}%,{DEEP} {68 if t else 72}%)"></div>'
    inner = header("Safety courses") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff">Be the one who<br>knows what to do.</h1>
    <div class="sub" data-qa="text" style="color:#fff;margin:14px 0 24px">First aid with CPR and AED training<br>for your crew.</div>
    <div class="sub" data-qa="text" style="color:#A9D5F1;font-weight:700;font-size:30px;margin-bottom:{40 if t else 32}px">Also: WHMIS, TDG, fall protection<br>and dust respirator safety</div>''' + footer(f"background:{NAVY}")
    return page(size, back, inner, (108, 98))

SAMPLES = [("1_drug_alcohol", da), ("2_mask_fit", mask), ("3_asbestos", asb), ("4_first_aid", cpr)]
def render(posts, out=OUT):
    rep = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in posts:
            for size, h in (("feed", 1350), ("tiktok", 1920)):
                pg = b.new_page(viewport={"width": 1080, "height": h}); f = f"{out}{name}_{size}"
                open(f + ".html", "w").write(fn(size)); pg.goto(f"file://{f}.html"); pg.wait_for_timeout(400)
                rep[f"{name}_{size}"] = pg.evaluate(QA_JS, size == "tiktok")
                pg.screenshot(path=f + ".jpg", type="jpeg", quality=93); pg.close()
        b.close()
    return rep
if __name__ == "__main__": print(json.dumps(render(SAMPLES), indent=1))
