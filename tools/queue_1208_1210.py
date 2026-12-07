import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"

def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350))
    (d / f"{name}-tiktok.html").write_text(fn(1920))

# ---------- Tue Dec 8 ----------
emit("2026-12-08", "1-stores-1000", lambda H: bold(H, NAVY, "#fff", BLUE, "For Edmonton shops",
    "Sell online<br>in 4 steps.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:16px">Your BringYa Shop</div>' +
    steps_html([("1","List your products","At your own price"),("2","Orders come in","Customers pay by card"),
                ("3","Pack and tap Ready","A rider is sent only then"),("4","Get paid","To your bank, after delivery")]),
    "bringya.ca/business", [("department_store",680,-20,300,6),("shopping_bags",820,330,210,10),("money_bag",660,520,200,-8)],
    card_w=600))
emit("2026-12-08", "2-customers-1200", lambda H: phone(H, LIME, NAVY, BLUE, "Across Edmonton",
    "Parcels. Food.<br>Shopping. One app.", "customer-home",
    ["Send a package", "Shop local stores", "Track it live", "Starting from $9.99"], "bringya.ca",
    h1size=84, objects=[("package",330,560,170,-10)]))
emit("2026-12-08", "3-riders-1800", lambda H: bold(H, BLUE, "#fff", LIME, "Ride with BringYa",
    "Promos never<br>cut your pay.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE">When a customer uses a promo</div>'
    '<div style="display:flex;justify-content:space-between;align-items:center;margin:18px 0;padding:18px 20px;border-radius:18px;background:#F4F7FF"><span style="font-size:26px;font-weight:600">Customer discount</span><b style="font-size:28px">BringYa pays</b></div>'
    '<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 20px;border-radius:18px;background:#DDFB33"><span style="font-size:26px;font-weight:600">Your payout</span><b style="font-size:28px">Unchanged</b></div>'
    '<div style="font-size:21px;color:#5B6890;font-weight:500;margin-top:16px">And you see it before you accept every job.</div>',
    "bringya.ca/become-a-rider", [("motor_scooter",640,40,340,-4),("money_bag",800,420,210,8),("package",600,520,180,-10)], card_w=560, sky="#fff"))

# ---------- Wed Dec 9 ----------
emit("2026-12-09", "1-stores-1000", lambda H: photo_hero(H, "cafe-owner-arms-crossed", "50% 30%", BLUE, "For Edmonton cafés & shops",
    "Your café.<br>Delivered.",
    steps_html([("✓","No vans, no drivers","We handle delivery"),("✓","$0 monthly fee","No subscription"),
                ("✓","Card-only checkout","No cash handling"),("✓","Pause anytime","Set your own hours")], cols=1 if H>1500 else 2),
    "bringya.ca/business", h1size=96))
emit("2026-12-09", "2-customers-1200", lambda H: photo_hero(H, "woman-at-door-with-grocery-bags", "50% 30%", NAVY, "Same day",
    "Groceries to your<br>door, same day.",
    '<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap"><div style="background:#DDFB33;border-radius:20px;padding:18px 24px"><div style="font-size:20px;font-weight:700">Starting from</div><div style="font-size:60px;font-weight:900;letter-spacing:-.03em;line-height:1">$9.99</div></div>'
    '<div style="flex:1;min-width:300px;font-size:27px;font-weight:600;line-height:1.35;color:#3C4A73">Groceries, pharmacy and essentials from local Edmonton shops. Card checkout, live tracking, PIN handoff.</div></div>',
    "bringya.ca", h1size=86))
emit("2026-12-09", "3-riders-1800", lambda H: bold(H, LIME, NAVY, NAVY, "Ride with BringYa",
    "How riding<br>with us works.",
    steps_html([("1","Go online","Whenever you choose"),("2","See the payout","Before you accept"),
                ("3","Pick up & deliver","Photo proof + PIN"),("4","Get paid","Bank or Interac")]),
    "bringya.ca/become-a-rider", [("motor_scooter",650,20,340,-4),("round_pushpin",890,360,150,10),("package",680,520,210,-8)],
    card_w=560))

# ---------- Thu Dec 10 ----------
emit("2026-12-10", "1-stores-1000", lambda H: bold(H, LIGHT, NAVY, BLUE, "For Edmonton shops",
    "$0 monthly fee.<br>Really.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:12px">How BringYa earns</div>'
    '<div style="font-size:28px;font-weight:700;line-height:1.3">You set your price. We add our commission on top, so customers see the shelf price.</div>'
    '<div style="margin-top:18px;padding:16px 20px;border-radius:16px;background:#DDFB33;font-size:26px;font-weight:800">You get your full price, paid to your bank</div>',
    "bringya.ca/business", [("convenience_store",0,0,0,0)][:0] + [("department_store",690,-10,290,6),("money_bag",840,360,210,-8),("shopping_bags",660,540,190,8)],
    card_w=580))
emit("2026-12-10", "2-customers-1200", lambda H: photo_hero(H, "edmonton-skyline-winter", "50% 60%", NAVY, "Edmonton winter",
    "Too cold to go out?<br>We'll bring it.",
    steps_html([("1","Book in the app","Price shown first"),("2","Track it live","Share the link"),("3","PIN handoff","Into your hands")], cols=1 if H>1500 else 3),
    "bringya.ca", h1size=84))
emit("2026-12-10", "3-riders-1800", lambda H: photo_hero(H, "courier-gives-package-to-client-street", "45% 40%", NAVY, "Now welcoming riders",
    "Deliver across<br>Edmonton. Your way.",
    steps_html([("✓","Go online anytime","You choose your hours"),("✓","Payout shown first","Accept or decline"),
                ("✓","Tips mostly yours","Small platform fee"),("✓","Paid to your bank","Or Interac")], cols=1 if H>1500 else 2),
    "bringya.ca/become-a-rider", h1size=84))
print("built")
