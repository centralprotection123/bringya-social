"""Dec 29 (both business): water testing for farms (09:00) + lung function tests for oil and gas crews (18:00).
Facts: cenlabs.ca/services/water-quality-analysis, /pulmonary-function-testing; alberta.ca/testing-farm-drinking-water
(test private supplies at least yearly; clear water is not proof); ccohs.ca (spirometry = how much and how fast)."""
import json, math, os, shutil
from samples_cen import *
def water(size):
    t = size == "tiktok"; pw, ph, px, py = (1200, 800, -60, 378) if t else (1080, 720, 0, 126)
    k = pw / 1800
    back = f'''<div style="position:absolute;inset:0;background:linear-gradient(180deg,#1b202d 0,#1b202d {py+60}px,{DEEP} {py+ph-40}px)"></div>
    <div class="photo" style="left:{px}px;top:{py}px;width:{pw}px;height:{ph}px;background-image:url({PH}cenlabs-water-glass-a.jpg);background-size:100% 100%;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 12%,#000 80%,transparent 100%)"></div>'''
    # callouts: dot inside the glass -> line -> label on the plain dark wall
    lx = 640; g = ""
    for (gx, gy), lab, i in [((760, 480), "Bacteria?", 0), ((640, 590), "Nitrate?", 1), ((770, 700), "Metals?", 2), ((600, 800), "Hardness?", 3)]:
        x, y = px + gx * k, py + gy * k; ly = (py + 300 * k) + i * (94 if t else 86)
        g += (f'<svg style="position:absolute;left:0;top:0" width="1080" height="{1920 if t else 1350}"><path d="M{x:.0f} {y:.0f} L{lx-60} {ly} H{lx-16}" fill="none" stroke="#7CC0EA" stroke-width="3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#7CC0EA" stroke="#fff" stroke-width="3"/></svg>'
              f'<div data-qa="text" style="position:absolute;left:{lx}px;top:{ly-32}px;color:#fff;font-weight:800;font-size:{46 if t else 48}px;line-height:64px;white-space:nowrap">{lab}</div>')
    inner = header("Farms", f"background:{BLUE};color:{DEEP}") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff;padding-bottom:20px;line-height:1.06">It looks clear.<br><span style="color:#7CC0EA">What is in it?</span></h1>
    <div class="sub" data-qa="text" style="color:#fff;font-weight:600;margin:{16 if t else 8}px 0 {40 if t else 28}px">Test your farm’s well or surface water.<br>Ask our lab for a quote.</div>''' + footer(f"background:{NAVY}")
    return page(size, back + g, inner, (116, 118))
def lung(size):
    t = size == "tiktok"; W, H = (872, 560) if t else (952, 470)
    x0, y0, x1, y1 = 60, H - 62, W - 40, 60
    pts = [(x0 + (x1 - x0) * s / 100, y0 - (y0 - y1 - 40) * (1 - math.exp(-s / 100 * 6.2))) for s in range(101)]
    line = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts); area = line + f" L{x1} {y0} L{x0} {y0} Z"
    f = pts[14]; e = pts[84]
    def lab(x, y, s, sub): return f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px"><div data-qa="text" style="font-weight:900;font-size:40px;line-height:1.35;color:{INK};white-space:nowrap">{s}</div><div data-qa="text" style="font-weight:500;font-size:30px;line-height:1.25;white-space:nowrap">{sub}</div></div>'
    card = f'''<div style="position:relative;width:{W}px;height:{H}px;background:#fff;border-radius:26px;box-shadow:0 14px 40px rgba(20,30,60,.28)">
    <svg width="{W}" height="{H}" style="position:absolute;left:0;top:0"><path d="{area}" fill="{SKY}"/><path d="M{x0} {y1-20} V{y0} H{x1}" fill="none" stroke="#B9CAD8" stroke-width="4" stroke-linecap="round"/>
    <path d="{line}" fill="none" stroke="{BLUE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="{f[0]:.0f}" cy="{f[1]:.0f}" r="15" fill="{DEEP}" stroke="#fff" stroke-width="5"/><circle cx="{e[0]:.0f}" cy="{e[1]:.0f}" r="15" fill="{DEEP}" stroke="#fff" stroke-width="5"/></svg>
    {lab(f[0]+44, f[1]+10, "How fast", "the air comes out")}{lab(e[0]-170, e[1]+36, "How much", "air in total")}
    <div data-qa="text" style="position:absolute;right:40px;bottom:12px;font-weight:500;font-size:26px;color:#5B6B7C">Example breathing curve</div></div>'''
    back = f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,{INK} 0%,#17598A 100%)"></div><div style="position:absolute;left:-300px;top:{260 if t else 120}px;width:820px;height:820px;border-radius:120px;transform:rotate(45deg);background:rgba(255,255,255,.05)"></div>'
    inner = header("Oil and gas") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff">Breathe in. Blow out.<br><span style="color:#BFE1F6">That’s the lung test.</span></h1>
    <div style="margin:{34 if t else 22}px 0 {34 if t else 24}px">{card}</div>
    <div class="sub" data-qa="text" style="color:#fff;font-weight:600;margin-bottom:{40 if t else 26}px">For crews who wear respirators or work<br>around dust and fumes. Book your team.</div>''' + footer()
    return page(size, back, inner, (107, 98))
if __name__ == "__main__":
    P = [("1-0900-farm-water", water), ("2-1800-lung-function", lung)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-29/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
