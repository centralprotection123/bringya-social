"""Dec 21 posts (winter solstice, 4 days to Christmas) in the v2 editorial photo style."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-21"

def photo_ed(H, photo, pos, url, kicker, head, accent, sub, tail=""):
    tall = H > 1500
    ph = 1180 if tall else 880
    css = f"""
.c{{background:{INK};color:#fff}}
.ph{{position:absolute;left:0;top:0;width:100%;height:{ph}px;object-fit:cover;object-position:{pos}}}
.fade{{position:absolute;left:0;right:0;top:{ph-640}px;height:640px;background:linear-gradient(180deg,rgba(6,16,46,0),{INK} 92%)}}
.topfade{{position:absolute;left:0;right:0;top:0;height:{480 if tall else 300}px;background:linear-gradient(180deg,rgba(6,16,46,.6),rgba(6,16,46,0))}}
.kick{{position:absolute;left:72px;top:{(1000 if tall else 650)}px;font-size:26px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;right:72px;top:{(1050 if tall else 700)}px;font-size:{112 if tall else 104}px}}
.hh em{{font-style:normal;color:{LIME}}}
.sub{{position:absolute;left:72px;width:880px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.78)}}
.tail{{position:absolute;right:72px;bottom:{(330 if tall else 64)+(130 if tall else 120)}px;font-weight:900;font-size:56px;letter-spacing:-.03em;color:{LIME}}}
"""
    body = f"""<img class="ph" src="{A}/photos/{photo}.jpg"><div class="topfade"></div><div class="fade"></div>
{logo(True)}<div class="url" style="color:#fff">{url}</div>
<div class="kick">{kicker}</div>
<div class="h hh">{head}<br><em>{accent}</em></div>
{f'<div class="tail">{tail}</div>' if tail else ''}
<div class="k sub">{sub}</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", lambda H: photo_ed(H, "florist-on-phone-in-shop", "50% 30%", "bringya.ca/business", "4 days to Christmas",
   "Phone ringing?", "Go online today.",
   "Customers browse your gifts on BringYa and pay by card. You tap Ready, a rider delivers it the same day. No monthly fee.")),
 ("2-customers-1200", lambda H: photo_ed(H, "courier-at-brick-house-door", "50% 35%", "bringya.ca", "Shortest day of the year",
   "Less daylight.", "Fewer errands.",
   "Groceries, last gifts, parcels to family. Same day across Edmonton, tracked live, PIN at the door.", "From $9.99")),
 ("3-riders-1800", lambda H: photo_ed(H, "edmonton-skyline-winter", "50% 60%", "bringya.ca/become-a-rider", "Ride with BringYa",
   "Short shift or long.", "You decide.",
   "Go online when you want, see the payout before you accept, and get paid to your bank.")),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
