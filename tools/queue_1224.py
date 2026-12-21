"""Dec 24 posts (Christmas Eve), v2 editorial style."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-24"

def riders(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    ic = f"{A}/bringya-icon.png"
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{left:-200px;top:{y0+300}px;width:1480px;height:1000px;background:radial-gradient(closest-side,rgba(21,76,254,.5),rgba(21,76,254,0))}}
.kick{{position:absolute;left:72px;top:{y0+(170 if tall else 140)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(220 if tall else 190)}px;font-size:{140 if tall else 132}px}}
.hh em{{font-style:normal;color:{LIME}}}
.stack{{position:absolute;left:72px;right:72px;top:{y0+(640 if tall else 560)}px;display:flex;flex-direction:column;gap:18px}}
.n{{display:flex;gap:22px;align-items:center;background:rgba(255,255,255,.94);color:{NAVY};border-radius:34px;padding:28px 32px}}
.n.dim{{opacity:.5;transform:scale(.96)}}
.n img{{width:72px;height:72px;border-radius:18px;flex:none}}
.n .t{{flex:1}}
.n .r{{display:flex;justify-content:space-between;font-size:23px;font-weight:700;color:#55607f}}
.n b{{display:block;font-size:34px;font-weight:700;letter-spacing:-.01em;line-height:1.25;margin-top:4px}}
.sub{{position:absolute;left:72px;width:880px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.78)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/become-a-rider</div>
<div class="abs glow"></div>
<div class="kick">Christmas Eve</div>
<div class="h hh">Thank you,<br><em>riders.</em></div>
<div class="stack">
 <div class="n dim"><img src="{ic}"><div class="t"><div class="r"><span>BRINGYA</span><span>17:42</span></div><b>Delivered. PIN matched.</b></div></div>
 <div class="n"><img src="{ic}"><div class="t"><div class="r"><span>BRINGYA</span><span>now</span></div><b>Delivered. PIN matched. Merry Christmas 🎄</b></div></div>
</div>
<div class="k sub">Every gift that made it across Edmonton this month made it because of you. Want to join them? Apply at bringya.ca.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", lambda H: photo_ed(H, "cafe-owner-arms-crossed", "50% 30%", "bringya.ca/business", "Christmas Eve",
   "Closing early?", "Pause in one tap.",
   "Set holiday hours or pause your BringYa shop anytime, and switch back on when you reopen. Merry Christmas from BringYa.")),
 ("2-customers-1200", lambda H: photo_ed(H, "grocery-bag-handover", "50% 35%", "bringya.ca", "Christmas Eve",
   "Forgot it?", "We'll bring it.",
   "Last groceries, a gift, a parcel to family. Same day across Edmonton, PIN at the door.", "From $9.99")),
 ("3-riders-1800", riders),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
