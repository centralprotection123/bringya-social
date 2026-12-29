"""Dec 30: pre-employment drug and alcohol testing for warehouses (09:00, business) + TDG training (18:00, course).
Facts: settings r009; cenlabs.ca/services/drug-screening, /tdg-transportation-of-dangerous-goods-training;
ccohs.ca/oshanswers/legisl/tdg/tdg_training.html (road certificate valid 36 months)."""
import json, os, shutil
from samples_cen import *
TICK = f'<svg width="44" height="44" viewBox="0 0 44 44" style="flex:none"><circle cx="22" cy="22" r="22" fill="{INK}"/><path d="M12 23l7 7 13-15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def hire(size):
    t = size == "tiktok"
    img = f"{PH}cenlabs-warehouse-tablet.jpg"
    if t: ph = f'<div class="photo" style="left:0;right:0;top:0;height:1010px;background-image:url({img});background-size:1240px auto;background-position:-160px -190px"></div><div style="position:absolute;left:0;right:0;top:925px;bottom:0;background:#fff;border-radius:56px 56px 0 0"></div>'
    else: ph = f'<div class="photo" style="left:592px;width:488px;top:0;height:1136px;border-radius:0 0 0 56px;background-image:url({img});background-size:1000px auto;background-position:-440px -150px"></div>'
    items = "".join(f'<div style="display:flex;align-items:center;gap:20px;margin-top:{18 if t else 24}px">{TICK}<div data-qa="text" style="font-weight:700;font-size:{34 if t else 33}px;line-height:1.22">{a}</div></div>' for a in
        (["Drug and alcohol testing", "Labs in Edmonton and Calgary", "On-site testing for your team"] if t else ["Drug and alcohol<br>testing", "Labs in Edmonton<br>and Calgary", "On-site testing<br>for your team"]))
    head = ('Hiring for January?<br><span style="color:%s">Test before day one.</span>' if t else 'Hiring for<br>January?<br><span style="color:%s">Test before<br>day one.</span>') % INK
    inner = header("Warehouses") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="width:max-content">{head}</h1>
    <div style="margin-top:{10 if t else 22}px;width:max-content">{items}</div>
    <div class="sub" data-qa="text" style="font-weight:800;color:{INK};width:max-content;margin:{30 if t else 44}px 0 {36 if t else 0}px">{"Call us with your start dates." if t else "Call us with your<br>start dates."}</div>{"" if t else '<div style="flex:1"></div><div style="height:30px"></div>'}''' + footer()
    return page(size, f'<div style="position:absolute;inset:0;background:#fff"></div>{ph}', inner, (88, 86))
def tdg(size):
    t = size == "tiktok"
    back = f'<div style="position:absolute;inset:0;background:{DEEP}"></div><div style="position:absolute;right:-330px;top:{330 if t else 60}px;width:860px;height:860px;background:{NAVY};border-radius:110px;transform:rotate(45deg)"></div>'
    g = 10; rows = ""
    for y in range(3):
        cells = "".join(f'<div style="flex:1;height:{62 if t else 56}px;border-radius:10px;background:{"#7CC0EA" if (y, m) == (2, 11) else BLUE if y == 2 else "#2F7FB5" if y == 1 else INK};{"box-shadow:0 0 0 5px #fff" if (y, m) == (2, 11) else ""}"></div>' for m in range(12))
        rows += f'<div style="display:flex;align-items:center;gap:22px;margin-top:{18 if t else 16}px"><div data-qa="text" style="width:120px;flex:none;color:#fff;font-weight:700;font-size:32px;white-space:nowrap">Year {y+1}</div><div style="flex:1;display:flex;gap:{g}px">{cells}</div></div>'
    inner = header("TDG training", f"background:{BLUE};color:{DEEP}") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff">When did your crew<br>last take TDG?</h1>
    <div style="display:flex;align-items:center;gap:30px;margin-top:{8 if t else 6}px"><div data-qa="text" style="color:#7CC0EA;font-weight:900;font-size:{210 if t else 190}px;line-height:1.32;letter-spacing:-9px;padding-right:9px">36</div>
    <div data-qa="text" style="color:#fff;font-weight:700;font-size:38px;line-height:1.28">months is how long<br>a TDG certificate is<br>valid for road transport.</div></div>
    <div style="margin-top:{-12 if t else -20}px">{rows}</div>
    <div class="sub" data-qa="text" style="color:#fff;font-weight:600;margin:{44 if t else 32}px 0 {44 if t else 30}px">Time for a refresher, or new people to train?<br>Ask us about TDG training for your crew.</div>''' + footer(f"background:#fff;color:{DEEP}", f"background:{DEEP};color:#fff")
    return page(size, back, inner, (104, 92))
if __name__ == "__main__":
    P = [("1-0900-warehouse-hiring", hire), ("2-1800-tdg", tdg)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-30/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
