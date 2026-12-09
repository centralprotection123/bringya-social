import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))

emit("2026-12-12", "1-stores-1000", lambda H: photo_hero(H, "florist-on-phone-in-shop", "55% 35%", BLUE, "For Edmonton shops",
    "Orders by phone?<br>Take them online.",
    steps_html([("✓","Customers order in the app","Or on bringya.ca"),("✓","Card payment at checkout","No cash handling"),
                ("✓","Tap Ready when packed","A rider is sent only then"),("✓","Paid to your bank","After delivery")], cols=1 if H>1500 else 2),
    "bringya.ca/business", h1size=84))

emit("2026-12-12", "2-customers-1200", lambda H: photo_hero(H, "courier-hands-box-to-woman-at-door", "55% 40%", NAVY, "Saturday errands",
    "Send it across<br>Edmonton today.",
    '<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap"><div style="background:#DDFB33;border-radius:20px;padding:18px 24px"><div style="font-size:20px;font-weight:700">Starting from</div><div style="font-size:60px;font-weight:900;letter-spacing:-.03em;line-height:1">$9.99</div></div>'
    '<div style="flex:1;min-width:300px;font-size:27px;font-weight:600;line-height:1.35;color:#3C4A73">Gifts, documents, a forgotten bag. Parcels up to 15 kg, door to door, with a PIN at handoff.</div></div>',
    "bringya.ca", h1size=86))

emit("2026-12-12", "3-riders-1800", lambda H: bold(H, BLUE, "#fff", LIME, "Ride with BringYa",
    "Free weekend?<br>Go Rider mode.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:14px">One BringYa app, two modes</div>'
    '<div style="display:flex;gap:12px;margin-bottom:18px"><span style="flex:1;text-align:center;border-radius:16px;padding:16px;font-size:26px;font-weight:700;background:#F4F7FF;color:#5B6890">Customer</span><span style="flex:1;text-align:center;border-radius:16px;padding:16px;font-size:26px;font-weight:800;background:#DDFB33;color:#0B1B4D">Rider ✓</span></div>'
    + steps_html([("1","Get approved","Apply on bringya.ca"),("2","Go online","Whenever you choose"),("3","See the payout","Before you accept")]),
    "bringya.ca/become-a-rider", [("motor_scooter",650,0,320,-4),("mobile_phone",860,330,170,10),("money_bag",660,500,180,-8)],
    h1size=96, card_w=560, sky="#fff"))
print("built")
