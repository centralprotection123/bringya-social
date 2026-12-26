"""Dec 27: hearing tests for manufacturers (09:00, business) + WHMIS course (18:00, course).
Facts: cenlabs.ca/services/audiometric-testing, /noise-testing-services, /whmis-training; ccohs.ca WHMIS labels."""
import json, os, shutil
from samples_cen import *
def hearing(size):
    t = size == "tiktok"; y, w, h = (420, 520, 800) if t else (0, 500, 880)
    back = f'''<div style="position:absolute;inset:0;background:{SKY}"></div>
    <div class="photo" style="right:0;top:{y}px;width:{w}px;height:{h}px;border-radius:0 0 0 {56}px;{"border-top-left-radius:56px;" if t else ""}background-image:url({PH}cenlabs-worker-earmuffs.jpg);background-size:auto {h if t else 880}px;background-position:{"40% 0" if t else "38% 0"}"></div>'''
    cards = [("New to the noise", "Baseline hearing test"), ("Later on", "Retest and compare"), ("On the floor", "Noise levels measured")]
    cs = "".join(f'<div style="flex:1;background:#fff;border-radius:20px;padding:22px 22px 24px;box-shadow:0 8px 26px rgba(35,35,63,.08)"><div data-qa="text" style="font-weight:700;font-size:{25 if t else 28}px;color:{INK};white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:800;font-size:{31 if t else 33}px;line-height:1.2;margin-top:8px">{b}</div></div>' for a, b in cards)
    inner = header("Manufacturing") + f'''
    <h1 data-qa="text" style="margin-top:{130 if t else 100}px;width:{470 if t else 500}px">Loud<br>shop floor?<br><span style="color:{INK}">Know your<br>crew's<br>hearing<br>baseline.</span></h1>
    <div class="sp"></div>
    <div style="display:flex;gap:16px">{cs}</div>
    <div class="sub" data-qa="text" style="margin:{32 if t else 24}px 0;font-weight:700;font-size:{33 if t else 35}px">Set up hearing tests for your team,<br>at our lab or at your site.</div>''' + footer()
    return page(size, back, inner, (88, 82))
FL = '<path d="M50 24c3 11 15 16 15 31a15 15 0 0 1-30 0c0-7 4-11 6-17 3 3 4 5 5 8 4-6 6-13 4-22z" fill="#111"/><rect x="34" y="73" width="32" height="4" fill="#111"/>'
EX = '<path d="M45 26h10l-2.5 30h-5z" fill="#111"/><circle cx="50" cy="66" r="5" fill="#111"/>'
def dia(i, s): return f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M50 5 95 50 50 95 5 50z" fill="#fff" stroke="#D3202A" stroke-width="6"/>{i}</svg>'
def whmis(size):
    t = size == "tiktok"; s = 140 if t else 108
    back = f'<div style="position:absolute;inset:0;background:{DEEP}"></div><div style="position:absolute;left:-300px;top:{260 if t else 60}px;width:820px;height:820px;background:{NAVY};border-radius:120px;transform:rotate(45deg)"></div>'
    def row(tag, body, last=False):
        return f'<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;padding:{20 if t else 13}px 0;{"" if last else "border-bottom:2px solid #D5DDE6"}"><div>{body}</div><div data-qa="text" style="background:{INK};color:#fff;font-weight:700;font-size:26px;padding:10px 18px;border-radius:99px;white-space:nowrap;flex:none">{tag}</div></div>'
    tx = lambda a, z=30, w=600: f'<div data-qa="text" style="font-weight:{w};font-size:{z}px;line-height:1.25">{a}</div>'
    label = f'<div style="background:#fff;border-radius:22px;padding:{18 if t else 10}px 32px;box-shadow:0 24px 60px rgba(0,0,0,.35)">' + row("Product name", tx("Parts cleaner (example)", 34, 800)) + row("Pictograms", f'<div style="display:flex;gap:14px">{dia(FL,s)}{dia(EX,s)}</div>') + row("Signal word", tx("Danger", 46, 900)) + row("Hazards", tx("Highly flammable liquid and vapour<br>Causes serious eye irritation")) + row("Precautions", tx("Keep away from heat,<br>sparks and open flames"), True) + '</div>'
    inner = header("Safety courses", f"background:{BLUE};color:{DEEP}") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff">Can your crew<br><span style="color:#7CC0EA">read this label?</span></h1>
    <div style="margin:{30 if t else 16}px 0 {30 if t else 20}px">{label}</div>
    <div class="sub" data-qa="text" style="color:#fff;margin-bottom:{36 if t else 22}px">WHMIS training covers labels, safety data<br>sheets, safe handling and emergencies.</div>''' + footer(f"background:{NAVY}")
    return page(size, back, inner, (106, 102))
if __name__ == "__main__":
    P = [("1-0900-hearing", hearing), ("2-1800-whmis", whmis)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-27/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
