"""Jan 1 (non-selling): New Year greeting (09:00) + walking on ice (18:00).
Facts: Alberta OHS bulletin GS014 "Working in winter" (open.alberta.ca): short shuffle-like steps, hands out of pockets,
use handrails, footwear with non-slip treads."""
import json, os, shutil
from samples_cen import *
def newyear(size):
    t = size == "tiktok"; H = 1920 if t else 1350; w, x, y = (1400, 160, 760) if t else (1190, 50, 560)
    ph = round(w * 1318 / 1800)
    back = f'''<div style="position:absolute;inset:0;background:{DEEP}"></div>
    <div class="photo" style="left:0;top:{y}px;width:1080px;height:{H-y}px;background-image:url({PH}cenlabs-sunrise-snow-a.jpg);background-size:{w}px {ph}px;background-repeat:no-repeat;background-position:{-x}px 0;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 {200 if t else 150}px)"></div>
    <div style="position:absolute;left:0;right:0;bottom:0;height:{620 if t else 260}px;background:linear-gradient(180deg,rgba(35,35,63,0),{DEEP} {70 if t else 100}%)"></div>'''
    inner = header("New Year's Day", f"background:{BLUE};color:{DEEP}") + f'''<h1 data-qa="text" style="color:#fff;margin-top:{56 if t else 44}px;line-height:1.04;padding-bottom:26px">Good morning,<br><span style="color:#7CC0EA">2027.</span></h1>
    <div class="sub" data-qa="text" style="color:#fff;font-size:40px;font-weight:600">Happy New Year, Alberta,<br>from all of us at Central Laboratories.</div>
    <div class="sp"></div>''' + footer(f"background:#fff;color:{DEEP}", f"background:{DEEP};color:#fff")
    return page(size, back, inner, (140, 122))
def boot(x, y, s, c, bg, flip):  # sole print, toe pointing right
    treads = "".join(f'<rect x="{i}" y="-40" width="7" height="80" fill="{bg}"/>' for i in (16, 39, 62, -62))
    return f'''<g transform="translate({x} {y}) scale({s} {(-s if flip else s)*1.32})"><path fill="{c}" d="M-14,-19 C6,-25 24,-35 50,-33 C80,-30 96,-14 95,4 C94,22 76,31 50,28 C28,25 10,17 -14,17 Z"/>
    <path fill="{c}" d="M-34,-21 L-34,19 C-56,25 -84,21 -86,-1 C-84,-23 -56,-27 -34,-21 Z"/>{treads}</g>'''
def ice(size):
    t = size == "tiktok"; W = 872 if t else 952; lh = 300 if t else 252
    def lane(title, xs, bg, fg, s):
        m = lh / 2 + 32
        g = "".join(boot(x, m + (-42 if i % 2 else 42) * (1.15 if t else 1), s, fg, bg, i % 2) for i, x in enumerate(xs))
        return f'''<div style="position:relative;height:{lh}px;background:{bg};border-radius:26px;overflow:hidden"><svg width="{W}" height="{lh}" style="position:absolute;left:0;top:0">{g}</svg>
        <div data-qa="text" style="position:absolute;left:32px;top:20px;font-weight:800;font-size:36px;color:{fg};white-space:nowrap">{title}</div></div>'''
    f = W / 952
    tips = "".join(f'<div style="flex:1;border-left:6px solid {BLUE};padding-left:18px"><div data-qa="text" style="font-weight:800;font-size:{31 if t else 34}px;line-height:1.24;white-space:nowrap">{a}</div></div>' for a in ("Hands out<br>of pockets", "Hold the<br>handrail", "Boots with<br>non-slip treads"))
    back = '<div style="position:absolute;inset:0;background:#fff"></div>'
    inner = header("Winter tip") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="padding-bottom:22px">Icy out?<br><span style="color:{INK}">Shorter steps.</span></h1>
    <div style="display:flex;flex-direction:column;gap:18px;margin-top:{26 if t else 12}px">
    {lane("Not this: long strides", [f*130, f*476, f*822], "#E6E8EE", "#5A5C78", .92)}
    {lane("This: short, shuffling steps", [f*v for v in (120, 239, 358, 477, 596, 715, 834)], INK, "#fff", .92)}</div>
    <div style="display:flex;gap:18px;margin:{40 if t else 28}px 0 {44 if t else 30}px">{tips}</div>''' + footer()
    return page(size, back, inner, (128, 112))
if __name__ == "__main__":
    P = [("1-0900-new-year", newyear), ("2-1800-icy-steps", ice)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2027-01-01/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
