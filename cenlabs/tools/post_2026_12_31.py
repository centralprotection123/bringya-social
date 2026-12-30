"""Dec 31 (both business): welding fume testing for fabrication shops (09:00) + one lab for crew and site, construction (18:00).
Facts: cenlabs.ca/services/welding-fumes-exposure-assessment (personal and area air sampling, lab analysis, report with
controls; manganese, chromium, nickel); ccohs.ca welding fumes (make-up depends on metal, rod, coatings); settings r009-r011."""
import json, os, shutil
from samples_cen import *
def weld(size):
    t = size == "tiktok"; img = f"{PH}cenlabs-welder-c.jpg"; oy = 195 if t else -150  # blur patch hides a shirt logo in the background
    back = f'''<div style="position:absolute;inset:0;background:{DEEP}"></div>
    <div class="photo" style="left:0;top:0;width:1080px;height:{1420 if t else 900}px;background-image:url({img});background-size:1080px auto;background-repeat:no-repeat;background-position:0 {oy}px;filter:brightness(1.35) contrast(1.02);-webkit-mask-image:linear-gradient(180deg,transparent {max(oy,0)}px,#000 {max(oy,0)+(130 if t else 0)}px)">
    <div style="position:absolute;left:385px;top:{oy+762}px;width:122px;height:52px;border-radius:26px;background:#1d2829;filter:blur(7px)"></div></div>
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(35,35,63,0) {34 if t else 38}%,{DEEP} {57 if t else 61}%)"></div>'''
    chips = "".join(f'<div data-qa="text" style="background:{NAVY};border:2px solid #7CC0EA;color:#fff;font-weight:700;font-size:33px;padding:14px 26px;border-radius:14px;white-space:nowrap">{c}</div>' for c in ["Manganese", "Chromium", "Nickel"])
    inner = header("Fabrication shops", f"background:{BLUE};color:{DEEP}") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff;line-height:1.06;padding-bottom:20px">Weld every shift?<br><span style="color:#7CC0EA">Measure the fume.</span></h1>
    <div class="sub" data-qa="text" style="color:#fff;margin-top:4px">We sample the air your welders breathe<br>and test it in the lab for metals such as:</div>
    <div style="display:flex;gap:16px;margin:24px 0 {30 if t else 24}px">{chips}</div>
    <div class="sub" data-qa="text" style="color:#fff;font-weight:800;margin-bottom:{44 if t else 28}px">Ask for a quote for your shop.</div>''' + footer(f"background:#fff;color:{DEEP}", f"background:{DEEP};color:#fff")
    return page(size, back, inner, (112, 98))
def onelab(size):
    t = size == "tiktok"
    def panel(title, items, bg, tc, dot):
        g = "".join(f'<div style="display:flex;align-items:center;gap:16px"><div style="width:14px;height:14px;border-radius:50%;background:{dot};flex:none"></div><div data-qa="text" style="font-weight:600;font-size:{33 if t else 34}px;line-height:1.3;color:#fff;white-space:nowrap">{i}</div></div>' for i in items)
        return f'''<div style="background:{bg};border-radius:28px;padding:{36 if t else 26}px 36px {38 if t else 30}px"><div data-qa="text" style="font-weight:900;font-size:{54 if t else 52}px;letter-spacing:-1px;line-height:1.25;color:{tc}">{title}</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;column-gap:{40 if t else 70}px;row-gap:{18 if t else 12}px;margin-top:{16 if t else 10}px">{g}</div></div>'''
    back = f'<div style="position:absolute;inset:0;background:{SKY}"></div><div style="position:absolute;right:-300px;top:{200 if t else -40}px;width:760px;height:760px;background:#fff;border-radius:110px;transform:rotate(45deg)"></div>'
    inner = header("Construction") + f'''<div class="sp"></div>
    <div class="sub" data-qa="text" style="font-weight:800;font-size:38px;color:{INK}">Planning your 2027 projects?</div>
    <h1 data-qa="text" style="margin-top:6px;line-height:1.06;padding-bottom:20px">One lab for your<br>crew <span style="color:{INK}">and your site.</span></h1>
    <div style="display:flex;flex-direction:column;gap:18px;margin:{26 if t else 10}px 0 {34 if t else 22}px">
    {panel("Your crew", ["Drug and alcohol", "Mask fit", "Hearing", "Lung function"], INK, "#fff", "#BFE1F6")}
    {panel("Your site", ["Asbestos", "Silica dust", "Noise", "Indoor air"], NAVY, "#7CC0EA", "#7CC0EA")}</div>
    <div class="sub" data-qa="text" style="font-weight:700;margin-bottom:{40 if t else 24}px">Call us to set up testing for the new year.</div>''' + footer()
    return page(size, back, inner, (112, 98))
if __name__ == "__main__":
    P = [("1-0900-welding-fume", weld), ("2-1800-one-lab", onelab)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-31/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
