import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))
D = "2026-12-18"
emit(D, "1-stores-1000", lambda H: photo_hero(H, "cafe-owners-open-sign", "50% 40%", BLUE, "1 week to Christmas",
    "Open in store.<br>Open online too.",
    steps_html([("✓","Customers order in the app","Or on bringya.ca"),("✓","Card payment at checkout","No cash handling"),
                ("✓","Same-day delivery","Across Edmonton"),("✓","No monthly fee","Paid to your bank")], cols=1 if H>1500 else 2),
    "bringya.ca/business", h1size=84))
emit(D, "2-customers-1200", lambda H: photo_hero(H, "woman-at-door-with-grocery-bags", "50% 35%", NAVY, "1 week to Christmas",
    "Forgot something<br>for the party?",
    '<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap"><div style="background:#DDFB33;border-radius:20px;padding:18px 24px"><div style="font-size:20px;font-weight:700">Starting from</div><div style="font-size:60px;font-weight:900;letter-spacing:-.03em;line-height:1">$9.99</div></div>'
    '<div style="flex:1;min-width:300px;font-size:27px;font-weight:600;line-height:1.35;color:#3C4A73">Groceries, party supplies, last-minute gifts from local shops. Same day to your door.</div></div>',
    "bringya.ca", h1size=86))
emit(D, "3-riders-1800", lambda H: photo_hero(H, "edmonton-downtown-towers", "50% 50%", NAVY, "Ride with BringYa",
    "Free Friday?<br>Go online.",
    steps_html([("1","Get approved","Apply on bringya.ca"),("2","Go online","Whenever you choose"),("3","See the payout","Before you accept")], cols=1 if H>1500 else 3),
    "bringya.ca/become-a-rider", h1size=96))
print("built")
