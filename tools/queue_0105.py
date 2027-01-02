"""Jan 5 2027 (Tue). Rotation: 12:00 delivery customers, 18:00 Carpool Captains (coming soon)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2027-01-05"

def customers(H):
    """bold price."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.7}}
.fr{{position:absolute;left:76px;top:{y0+(220 if tall else 190)}px;font-weight:800;font-size:60px;letter-spacing:-.02em}}
.n{{position:absolute;left:48px;top:{y0+(280 if tall else 250)}px;font-weight:900;font-size:{330 if tall else 300}px;line-height:1;letter-spacing:-.08em;color:{BLUE}}}
.n sup{{font-size:.45em;vertical-align:.9em;letter-spacing:-.02em}}
.hh{{position:absolute;left:72px;top:{y0+(680 if tall else 600)}px;font-size:{128 if tall else 112}px;letter-spacing:-.06em}}
.pk{{position:absolute;right:60px;top:{y0+(980 if tall else 820)}px;width:{280 if tall else 220}px;transform:rotate(-8deg);filter:drop-shadow(0 40px 30px rgba(10,22,64,.35))}}
.sub{{position:absolute;left:72px;width:{620 if tall else 600}px;top:{y0+(1000 if tall else 860)}px}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="kick">Same-day delivery, Edmonton</div>
<div class="fr">Starting from</div>
<div class="n"><sup>$</sup>9.99</div>
<div class="h hh">There today.</div>
<img class="pk" src="{A}/3d/package_3d.png">
<div class="k sub">Send a parcel or order from local shops, and it arrives the same day.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", lambda H: photo_ed(H, "cafe-owner-arms-crossed", "50% 30%", "bringya.ca/business", "For Edmonton shops",
   "Your regulars are online.", "Be there.",
   "List your shop on BringYa and get same-day orders across Edmonton. No monthly fee.")),
 ("2-customers-1200", customers),
 ("3-riders-1800", lambda H: photo_ed(H, "edmonton-skyline-winter", "50% 50%", "bringya.ca", "Carpool · coming soon",
   "Leaving town this weekend?", "Bring company.",
   "Offer your empty seats and share the fuel costs. BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.")),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
