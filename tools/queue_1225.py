"""Dec 25 posts (Christmas Day): warm greetings, no hard sell. v2 editorial style."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-25"

def stores(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    ic = f"{A}/bringya-icon.png"
    css = f"""
.c{{background:{BLUE};color:#fff}}
.hh{{position:absolute;left:72px;top:{y0+150}px;font-size:{120 if tall else 112}px}}
.hh em{{font-style:normal;color:{LIME}}}
.n{{position:absolute;left:72px;right:72px;top:{y0+(620 if tall else 520)}px;background:rgba(255,255,255,.96);color:{NAVY};border-radius:40px;padding:36px 38px;box-shadow:0 30px 60px rgba(4,16,70,.4)}}
.row{{display:flex;gap:22px;align-items:center}}
.row img{{width:80px;height:80px;border-radius:20px}}
.meta{{flex:1;display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#55607f}}
.t{{font-size:44px;font-weight:800;letter-spacing:-.02em;margin-top:22px;line-height:1.2}}
.sub{{position:absolute;left:72px;width:880px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.85)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="h hh">Merry Christmas,<br><em>Edmonton shops.</em></div>
<div class="n"><div class="row"><img src="{ic}"><div class="meta"><span>BRINGYA SHOPS</span><span>Dec 25</span></div></div>
<div class="t">Thank you for every order you packed this season. 🎄</div></div>
<div class="k sub">Rest up, enjoy the day with your people. We'll be here when you're back.</div>"""
    return page(H, css, body)

def customers(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.hh{{position:absolute;left:72px;top:{y0+(220 if tall else 180)}px;font-size:{176 if tall else 164}px;letter-spacing:-.06em}}
.gift{{position:absolute;right:30px;top:{y0+(840 if tall else 700)}px;width:{430 if tall else 380}px;transform:rotate(8deg);filter:drop-shadow(0 40px 30px rgba(11,27,77,.3))}}
.sub{{position:absolute;left:72px;width:560px;bottom:{(330 if tall else 64)+10}px}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="h hh">Merry<br>Christmas,<br>Edmonton.</div>
<img class="gift" src="{A}/3d/wrapped_gift_3d.png">
<div class="k sub">From all of us at BringYa. Thank you for keeping it local this year.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", stores),
 ("2-customers-1200", customers),
 ("3-riders-1800", lambda H: photo_ed(H, "edmonton-walterdale-bridge-night", "50% 50%", "bringya.ca", "Christmas Day",
   "Merry Christmas,", "Edmonton riders.",
   "To everyone riding today, and everyone at home: thank you from all of us at BringYa.")),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
