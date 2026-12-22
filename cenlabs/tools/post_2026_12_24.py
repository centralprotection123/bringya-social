"""Dec 24: indoor air quality (09:00) + Christmas greeting (18:00)."""
import json, os, shutil
from samples_cen import *
def air(size):
    t = size == "tiktok"
    back = f'<div style="position:absolute;inset:0;background:{SKY}"></div><div style="position:absolute;left:-300px;top:{-60 if t else -300}px;width:820px;height:820px;background:#D5E9F6;border-radius:120px;transform:rotate(45deg)"></div>'
    items = [("Mould spores", "Damp spots and past leaks"), ("Dust", "Renovation and dry air"), ("VOCs", "Paint, cleaners, furniture"), ("Carbon dioxide", "Too little fresh air")]
    tiles = "".join(f'<div style="background:#fff;border-radius:22px;padding:{34 if t else 28}px 30px;box-shadow:0 8px 26px rgba(35,35,63,.08)"><div data-qa="text" style="font-weight:900;font-size:40px;color:{INK};white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:30px;line-height:1.25;margin-top:8px">{b}</div></div>' for a, b in items)
    inner = header("Indoor air quality") + f'''<div class="sp"></div>
    <h1 data-qa="text">Windows shut<br>all winter. <span style="color:{INK}">What is<br>in your air?</span></h1>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:{44 if t else 32}px">{tiles}</div>
    <div class="sub" data-qa="text" style="margin:{40 if t else 30}px 0 {44 if t else 32}px">We inspect your building, sample the air<br>and report what we find.</div>''' + footer()
    return page(size, back, inner, (112, 100))
def xmas(size):
    t = size == "tiktok"
    back = f'<div style="position:absolute;inset:0;background:#98c4e5"></div><div class="photo" style="left:0;right:0;bottom:{-230 if t else -190}px;height:{1920 if t else 1350}px;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 22%);background-image:url({PH}cenlabs-winter-trees-blue.jpg);background-size:auto 100%;background-position:{"22% 0" if t else "30% 0"}"></div>'
    inner = f'''<div class="hd"><div class="logo" data-qa="mock"><img class="qa-img" src="{LOGO}"></div></div>
    <h1 data-qa="text" style="margin-top:{40 if t else 50}px;padding-bottom:22px;color:{DEEP}">Merry Christmas,<br>Alberta.</h1>
    <div class="sub" data-qa="text" style="margin-top:12px;font-weight:600;color:{DEEP}">Wishing you a safe and restful holiday.</div>
    <div class="sp"></div><div class="sub" data-qa="text" style="align-self:flex-start;background:{DEEP};color:#fff;font-weight:700;font-size:30px;padding:20px 30px;border-radius:16px">From all of us at Central Laboratories</div>'''
    return page(size, back, inner, (112, 100))
if __name__ == "__main__":
    print(json.dumps(render([("1-0900-indoor-air", air), ("2-1800-christmas", xmas)]), indent=1))
    d = f"{ROOT}/cenlabs/posts/2026-12-24/"
    for n in ("1-0900-indoor-air", "2-1800-christmas"):
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
