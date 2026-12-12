import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))
D = "2026-12-15"
emit(D, "1-stores-1000", lambda H: photo_hero(H, "shop-owner-serving-customer", "40% 35%", BLUE, "10 days to Christmas",
    "Gift hunters are<br>searching now.",
    steps_html([("✓","Your shop in the app","Gifts, photos, prices"),("✓","Same-day across Edmonton","Riders come to you"),
                ("✓","Tap Ready when packed","A rider is sent only then"),("✓","No monthly fee","Paid to your bank")], cols=1 if H>1500 else 2),
    "bringya.ca/business", h1size=84))
emit(D, "2-customers-1200", lambda H: photo_hero(H, "florist-hands-bouquet-to-customer", "50% 30%", NAVY, "Can't be there?",
    "Send the gift<br>across town.",
    '<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap"><div style="background:#DDFB33;border-radius:20px;padding:18px 24px"><div style="font-size:20px;font-weight:700">Starting from</div><div style="font-size:60px;font-weight:900;letter-spacing:-.03em;line-height:1">$9.99</div></div>'
    '<div style="flex:1;min-width:300px;font-size:27px;font-weight:600;line-height:1.35;color:#3C4A73">Flowers, wrapped gifts, a card. Same day anywhere in Edmonton, tracked live, PIN at handoff.</div></div>',
    "bringya.ca", h1size=86))
emit(D, "3-riders-1800", lambda H: photo_hero(H, "winter-delivery-snowy-street", "50% 45%", NAVY, "Ride with BringYa",
    "Busy season.<br>Your schedule.",
    steps_html([("1","Get approved","Apply on bringya.ca"),("2","Go online","Whenever you choose"),("3","See the payout","Before you accept")], cols=1 if H>1500 else 3),
    "bringya.ca/become-a-rider", h1size=88))
print("built")
