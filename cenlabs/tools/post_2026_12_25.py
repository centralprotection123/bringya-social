"""Dec 25 (non-selling): home alarm check (09:00) + safe drive home (18:00).
Facts: calgary.ca carbon-monoxide-alarms, myhealth.alberta.ca smoke alarms, alberta.ca/safer-winter-highways."""
import json, os, shutil
from samples_cen import *
def alarms(size):
    t = size == "tiktok"
    back = f'<div style="position:absolute;inset:0;background:{DEEP}"></div><div style="position:absolute;left:-330px;bottom:{-60 if t else -260}px;width:900px;height:900px;background:{NAVY};border-radius:130px;transform:rotate(45deg)"></div>'
    steps = [("Press the test button", "Smoke and carbon monoxide alarms"), ("Listen for the alarm", "No sound? Change the battery or alarm"), ("Look at the outside vents", "Keep them clear of snow")]
    rows = "".join(f'<div style="display:flex;align-items:center;gap:28px;background:#fff;border-radius:22px;padding:{30 if t else 22}px 30px;margin-top:16px"><div data-qa="text" style="width:84px;height:84px;flex:none;border-radius:50%;background:{SKY};color:{INK};font-weight:900;font-size:46px;line-height:84px;text-align:center">{i}</div><div><div data-qa="text" style="font-weight:800;font-size:40px;line-height:1.2;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:31px;line-height:1.3;margin-top:4px;white-space:nowrap">{b}</div></div></div>' for i, (a, b) in enumerate(steps, 1))
    inner = header("Christmas Day", f"background:{BLUE};color:{DEEP}") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="color:#fff;padding-bottom:20px">Full house today?<br><span style="color:#7CC0EA">Test the alarms.</span></h1>
    <div class="sub" data-qa="text" style="color:#fff;margin:{22 if t else 14}px 0 {24 if t else 18}px">A quick check, once a month.</div>
    {rows}<div style="height:{44 if t else 34}px;flex:none"></div>''' + footer(f"background:#fff;color:{DEEP}", f"background:{DEEP};color:#fff")
    return page(size, back, inner, (112, 98))
def drive(size):
    t = size == "tiktok"; ph, off = (980, 15) if t else (760, 245)
    back = f'<div style="position:absolute;inset:0;background:#fff"></div><div class="photo" style="left:0;right:0;top:0;height:{ph}px;background-image:url({PH}cenlabs-winter-forest-sunset.jpg);background-size:1080px auto;background-position:0 {-off}px"></div><div style="position:absolute;left:0;right:0;top:{ph-56}px;bottom:0;background:#fff;border-radius:56px 56px 0 0"></div>'
    chips = "".join(f'<div data-qa="text" style="background:{SKY};color:{DEEP};font-weight:700;font-size:31px;padding:15px 24px;border-radius:14px;white-space:nowrap">{c}</div>' for c in ("Clear off all the snow", "Slow down", "Leave extra space"))
    inner = header("Christmas Day") + f'''<div class="sp"></div>
    <h1 data-qa="text">Heading home?<br><span style="color:{INK}">Take it slow.</span></h1>
    <div style="display:flex;flex-wrap:wrap;gap:14px;margin:{24 if t else 22}px 0 {36 if t else 34}px">{chips}</div>''' + footer()
    return page(size, back, inner, (116, 100))
if __name__ == "__main__":
    P = [("1-0900-alarm-check", alarms), ("2-1800-drive-home", drive)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-25/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
