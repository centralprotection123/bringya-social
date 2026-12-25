"""Dec 26 (non-selling): snow shovelling (09:00) + rest and sleep (18:00).
Facts: ccohs.ca snow_shovelling, ccohs.ca fatigue."""
import json, os, shutil
from samples_cen import *
def shovel(size):
    t = size == "tiktok"; ph, off = (930, 225) if t else (665, 425)
    back = f'<div style="position:absolute;inset:0;background:{DEEP}"></div><div class="photo" style="left:0;right:0;top:0;height:{ph}px;background-image:url({PH}cenlabs-snow-shovel-d.jpg);background-size:1080px auto;background-position:0 {-off}px"></div>'
    tips = [("Warm up", "Arms, legs and back first"), ("Layer up", "Light, warm layers and good boots"), ("Take breaks", "Often, with a warm drink")]
    rows = "".join(f'<div style="display:flex;align-items:baseline;gap:24px;border-top:2px solid rgba(255,255,255,.18);padding:{20 if t else 12}px 0"><div data-qa="text" style="color:#7CC0EA;font-weight:800;font-size:35px;width:225px;white-space:nowrap">{a}</div><div data-qa="text" style="color:#fff;font-weight:500;font-size:32px;white-space:nowrap">{b}</div></div>' for a, b in tips)
    inner = header("Winter tip") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff">Push the snow.<br><span style="color:#7CC0EA">Don't lift it.</span></h1>
    <div style="margin:{26 if t else 10}px 0 {30 if t else 18}px">{rows}</div>''' + footer(f"background:{NAVY}")
    return page(size, back, inner, (108, 98))
def rest(size):
    t = size == "tiktok"; y = 400 if t else 215
    back = f'''<div style="position:absolute;inset:0;background:{BLUE}"></div>
    <div style="position:absolute;right:{170 if t else 90}px;top:{y}px;width:{430 if t else 350}px;height:{430 if t else 350}px;border-radius:50%;background:#fff"></div>
    <div style="position:absolute;right:{290 if t else 190}px;top:{y-55}px;width:{400 if t else 325}px;height:{400 if t else 325}px;border-radius:50%;background:{BLUE}"></div>'''
    inner = header("Holiday weekend") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="padding-bottom:36px">Rest is<br>safety gear<br>too.</h1>
    <div class="sub" data-qa="text" style="font-size:38px;font-weight:600;margin:{10 if t else 0}px 0 {50 if t else 38}px">Fatigue makes good decisions harder.<br>Aim for 7 to 9 hours of sleep tonight.</div>''' + footer()
    return page(size, back, inner, (166, 158))
if __name__ == "__main__":
    P = [("1-0900-snow-shovel", shovel), ("2-1800-rest", rest)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-26/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
