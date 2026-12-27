"""Dec 28 (both business): alcohol testing for trucking fleets (09:00) + silica air testing for construction (18:00).
Facts: cenlabs.ca/services/alcohol-testing, /silica-exposure-assessments; ccohs.ca (cutting, drilling, grinding concrete makes silica dust)."""
import json, os, random, shutil
from samples_cen import *
def fleet(size):
    t = size == "tiktok"; ph = 830 if t else 600; z = 2900 if t else 2200
    back = f'''<div style="position:absolute;inset:0;background:{DEEP}"></div>
    <div class="photo" style="left:0;right:0;top:0;height:{ph}px;background-image:linear-gradient(180deg,rgba(57,57,95,.10),rgba(35,35,63,.28)),url({PH}cenlabs-truck-winter-b.jpg);background-size:auto,{z}px auto;background-position:0 0,{"-1390px -345px" if t else "-960px -335px"}"></div>
    <div style="position:absolute;left:0;top:{ph-12}px;width:100%;height:12px;background:{BLUE}"></div>'''
    chips = "".join(f'<div data-qa="text" style="background:{NAVY};border:2px solid rgba(124,192,234,.45);color:#fff;font-weight:700;font-size:{30 if t else 28}px;padding:14px {22 if t else 16}px;border-radius:14px;white-space:nowrap">{c}</div>' for c in ["Pre-employment", "Random", "Post-incident", "Return to duty"])
    inner = header("Trucking fleets") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff">DOT and non-DOT<br>drivers? <span style="color:#7CC0EA">One lab<br>for both.</span></h1>
    <div style="display:flex;gap:14px;flex-wrap:{"wrap" if t else "nowrap"};margin:{26 if t else 16}px 0 {26 if t else 20}px">{chips}</div>
    <div class="sub" data-qa="text" style="color:#fff;font-weight:600;margin-bottom:{36 if t else 24}px">Set up alcohol testing for your fleet,<br>at our lab or at your yard.</div>''' + footer(f"background:{NAVY}")
    return page(size, back, inner, (100, 92))
def dust(w, h, n, seed):
    r = random.Random(seed); o = ""
    for _ in range(n):
        x = w * (1 - r.random() ** 1.7); y = r.random() * h; s = r.choice([2, 2, 3, 3, 4, 6, 9]); a = .15 + .6 * r.random() * x / w
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s}" fill="{r.choice([INK, BLUE, NAVY])}" opacity="{a:.2f}"/>'
    return f'<svg width="{w}" height="{h}" style="display:block">{o}</svg>'
def silica(size):
    t = size == "tiktok"; top, hh = (400, 640) if t else (190, 470)
    back = f'<div style="position:absolute;inset:0;background:{SKY}"></div><div style="position:absolute;left:{620 if t else 600}px;top:{top}px;-webkit-mask-image:linear-gradient(180deg,transparent,#000 25%,#000 65%,transparent)">{dust(460 if t else 480, hh, 520 if t else 460, 7)}</div>'
    steps = [("Sample", "Air samples collected at your site"), ("Analyze", "Silica level measured in the lab"), ("Report", "Results and ways to control dust")]
    rows = "".join(f'<div style="display:flex;align-items:center;gap:24px;padding:{22 if t else 15}px 0;{"border-top:2px solid #DCE8F1" if i else ""}"><div data-qa="text" style="width:54px;height:54px;border-radius:50%;background:{INK};color:#fff;font-weight:800;font-size:30px;line-height:54px;text-align:center;flex:none">{i+1}</div><div data-qa="text" style="font-weight:800;font-size:36px;width:170px;flex:none">{a}</div><div data-qa="text" style="font-weight:500;font-size:{30 if t else 32}px;line-height:1.25">{b}</div></div>' for i, (a, b) in enumerate(steps))
    inner = header("Construction") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="font-size:{140 if t else 116}px;line-height:1.02;padding-bottom:28px;letter-spacing:-5px;width:max-content">Cut.<br>Drill.<br>Grind.</h1>
    <h1 data-qa="text" style="color:{INK};margin-top:0">How much silica<br>is in the air?</h1>
    <div style="background:#fff;border-radius:22px;padding:{12 if t else 8}px 28px;margin:{26 if t else 16}px 0 {26 if t else 20}px;box-shadow:0 8px 26px rgba(35,35,63,.08)">{rows}</div>
    <div class="sub" data-qa="text" style="font-weight:700;margin-bottom:{30 if t else 20}px">Book silica testing for your job site.</div>''' + footer()
    return page(size, back, inner, (84, 80))
if __name__ == "__main__":
    P = [("1-0900-fleet-alcohol", fleet), ("2-1800-silica", silica)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-28/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
