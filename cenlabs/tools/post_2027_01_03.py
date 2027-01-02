"""Jan 3: health assessments for trucking fleets (business, 09:00) + fall protection training (course, 18:00).
Facts: settings r010, r012; cenlabs.ca/services/health-assessment (return-to-work, checks matched to job demands, employers get fitness
status and work restrictions, medical details stay confidential); cenlabs.ca/services/fall-protection-training (topics);
Alberta OHS Code s.139 (3 m or more, some lower falls) and s.141 (training before the work starts)."""
import json, os, shutil
from PIL import Image, ImageFilter
from samples_cen import *
def truck_photo():
    """Cover the truck maker's badges and the licence plate."""
    im = Image.open(f"{ROOT}/brand/photos/cenlabs-truck-winter-a.jpg").convert("RGB")
    for src, dst in [((575, 664), (514, 662, 570, 682)), ((575, 660), (696, 656, 738, 675)), ((575, 775), (598, 805, 662, 824))]:
        w, h = dst[2] - dst[0], dst[3] - dst[1]; patch = im.crop((src[0], src[1], src[0] + w, src[1] + h)).filter(ImageFilter.GaussianBlur(3))
        m = Image.new("L", (w, h), 0); m.paste(255, (3, 3, w - 3, h - 3)); im.paste(patch, dst[:2], m.filter(ImageFilter.GaussianBlur(1.5)))
    f = f"{OUT}truck-clean.jpg"; im.save(f, quality=95); return f"file://{f}"
def tick(c, d):
    return f'<svg width="40" height="40" viewBox="0 0 40 40" style="flex:none"><circle cx="20" cy="20" r="20" fill="{c}"/><path d="{d}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def health(size):
    t = size == "tiktok"
    ph = 540 if t else 420; bg = "1560px auto;background-position:-300px -330px" if t else "1420px auto;background-position:-230px -285px"
    back = '<div style="position:absolute;inset:0;background:#fff"></div>'
    row = lambda s: f'<div style="display:flex;align-items:center;gap:16px;margin-top:14px">{tick(INK, "M11 21l6 6 12-13")}<div data-qa="text" style="font-weight:700;font-size:31px;white-space:nowrap">{s}</div></div>'
    lock = f'<svg width="40" height="44" viewBox="0 0 40 44" style="flex:none"><path d="M11 20v-7a9 9 0 0 1 18 0v7" fill="none" stroke="#7CC0EA" stroke-width="5"/><rect x="4" y="19" width="32" height="24" rx="6" fill="#7CC0EA"/></svg>'
    w = 872 if t else 952
    cards = f'''<div style="display:flex;gap:18px;position:relative;margin:-70px {20 if t else 28}px 0">
    <div style="flex:1.2;background:#fff;border-radius:22px;padding:26px 28px 30px;box-shadow:0 12px 36px rgba(35,35,63,.2)"><div data-qa="text" style="font-weight:600;font-size:30px;color:{INK}">You find out</div>{row("Fit for the job or not")}{row("Any work limits")}</div>
    <div style="flex:1;background:{NAVY};color:#fff;border-radius:22px;padding:26px 28px 30px;box-shadow:0 12px 36px rgba(35,35,63,.2)"><div data-qa="text" style="font-weight:600;font-size:30px;color:#A9D5F1">Stays private</div><div style="display:flex;gap:16px;margin-top:16px">{lock}<div data-qa="text" style="font-weight:700;font-size:31px;line-height:1.3">Your driver’s<br>medical details</div></div></div></div>'''
    inner = header("Trucking fleets") + f'''
    <h1 data-qa="text" style="margin-top:{48 if t else 34}px;line-height:1.06;padding-bottom:16px">Driver back after time off?<br><span style="color:{INK}">Check they’re ready.</span></h1>
    <div style="margin-top:{22 if t else 10}px;height:{ph}px;flex:none;border-radius:30px;background:url({truck_photo()}) no-repeat;background-size:{bg}"></div>{cards}
    <div class="sp"></div>
    <div class="sub" data-qa="text">Health assessments matched to the work your<br>drivers do. <b style="color:{INK}">Call to book.</b></div><div class="sp"></div>''' + footer()
    return page(size, back, inner, (78, 69))
def fall(size):
    t = size == "tiktok"
    H = 560 if t else 430; G = H - 32; R = G - 270   # ground and roof lines: 270 units = 3 m
    flakes = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".75"/>' for x, y, r in [(40,40,4),(150,70,3),(270,30,5),(390,62,3),(700,46,4),(905,30,5),(820,80,3)])
    clad = "".join(f'<rect x="{x}" y="{R}" width="3" height="270" fill="{DEEP}" opacity=".35"/>' for x in range(-90, 640, 26))
    door = lambda x, w: f'<rect x="{x-9}" y="{G-189}" width="{w+18}" height="189" fill="{DEEP}"/><rect x="{x}" y="{G-180}" width="{w}" height="180" fill="url(#dr)"/>' + "".join(f'<rect x="{x}" y="{G-180+36*i}" width="{w}" height="3" fill="{DEEP}" opacity=".28"/>' for i in range(1, 5)) + "".join(f'<rect x="{x+14+k*(w-28)/4+4:.0f}" y="{G-135}" width="{(w-28)/4-8:.0f}" height="20" rx="3" fill="#FFE2A6"/>' for k in range(4))
    lt = R - 62  # ladder runs past the roof edge
    lad = f'<g transform="translate(486 0)"><path d="M14 {R}V{G}M78 {R}V{G}" stroke="{DEEP}" stroke-width="9" opacity=".35"/>' + "".join(f'<rect x="4" y="{y}" width="60" height="7" fill="#D9DEE6"/>' for y in range(G - 26, lt + 10, -26)) + f'<path d="M4 {lt}V{G}M64 {lt}V{G}" stroke="#F5F8FB" stroke-width="9" stroke-linecap="round"/></g>'
    art = f'''<svg viewBox="0 0 952 {H}" style="width:100%;display:block;overflow:visible"><defs><linearGradient id="wl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2C2C50"/><stop offset="1" stop-color="#4B4B78"/></linearGradient><linearGradient id="dr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4EEF6"/><stop offset="1" stop-color="#B9CFE0"/></linearGradient><linearGradient id="sn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#D5E6F2"/></linearGradient></defs>{flakes}
    <rect x="-90" y="{R}" width="728" height="270" fill="url(#wl)"/>{clad}{door(-10, 200)}{door(236, 200)}
    <rect x="-90" y="{R}" width="728" height="14" fill="{DEEP}" opacity=".45"/><rect x="-90" y="{R-20}" width="742" height="22" fill="{DEEP}"/><path d="M-90 {R-20}V{R-34}Q20 {R-44} 140 {R-38}T400 {R-40}T630 {R-38}Q654 {R-36} 652 {R-20}Z" fill="url(#sn)"/>{lad}
    <rect x="-90" y="{G}" width="1300" height="60" fill="#fff"/>
    <line x1="666" y1="{R-16}" x2="800" y2="{R-16}" stroke="{DEEP}" stroke-width="4" stroke-dasharray="12 10"/>
    <line x1="736" y1="{R}" x2="736" y2="{G-16}" stroke="{DEEP}" stroke-width="8"/><path d="M720 {R+14}l16-26 16 26zM720 {G-26}l16 26 16-26z" fill="{DEEP}"/>
    <text x="762" y="{G-86}" font-family="D" font-weight="900" font-size="108" letter-spacing="-5" fill="{DEEP}">3 m</text></svg>'''
    top = 1120 if t else 815
    back = f'<div style="position:absolute;inset:0;background:{BLUE}"></div><div style="position:absolute;left:0;right:0;top:{top}px;bottom:0;background:#fff"></div>'
    chips = "".join(f'<div style="display:flex;align-items:center;gap:14px;width:50%;margin-top:14px">{tick(INK, "M11 21l6 6 12-13")}<div data-qa="text" style="font-weight:700;font-size:{30 if t else 32}px;white-space:nowrap">{c}</div></div>' for c in ["Spotting fall hazards", "Harnesses and gear", "Choosing anchor points", "Rescue procedures"])
    inner = header("Fall protection course") + f'''<h1 data-qa="text" style="margin-top:{54 if t else 44}px;line-height:1.04;padding-bottom:16px">Working 3 metres up?<br><span style="color:#fff">Training comes first.</span></h1>
    <div style="position:absolute;left:0;right:0;bottom:calc(100% - {top - (262 if t else 62) + 12}px)">{art}</div>
    <div style="position:absolute;left:0;right:0;bottom:0;top:{top - (262 if t else 62) + 30}px;display:flex;flex-direction:column"><div class="sub" data-qa="text" style="font-size:{31 if t else 33}px">In Alberta, crews need fall protection training<br>before they start work that calls for it.</div>
    <div style="display:flex;flex-wrap:wrap;margin-top:6px">{chips}</div><div class="sp"></div><div class="sub" data-qa="text" style="font-weight:800;color:{INK};margin-bottom:22px">Ask us about training for your crew.</div>{footer()}</div>'''
    return page(size, back, inner, (88, 80))
if __name__ == "__main__":
    P = [("1-0900-driver-health", health), ("2-1800-fall-protection", fall)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2027-01-03/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
