import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))

CAL = ('<div style="display:flex;gap:24px;align-items:center">'
       '<div style="flex:none;width:170px;border-radius:22px;overflow:hidden;box-shadow:0 10px 24px rgba(11,27,77,.18);text-align:center">'
       '<div style="background:#154CFE;color:#fff;font-size:24px;font-weight:800;padding:10px 0">DEC</div>'
       '<div style="background:#fff;font-size:92px;font-weight:900;letter-spacing:-.04em;line-height:1.1;padding:6px 0 10px">25</div></div>'
       '<div><div style="font-size:22px;font-weight:700;color:#154CFE">2 weeks to Christmas</div>'
       '<div style="font-size:30px;font-weight:800;line-height:1.2;margin-top:6px">Get your shop on BringYa before the rush.</div></div></div>'
       '<div style="margin-top:22px;display:grid;grid-template-columns:1fr 1fr;gap:12px">'
       + "".join(f'<div style="background:#F4F7FF;border-radius:14px;padding:14px 16px;font-size:23px;font-weight:700">✓ {t}</div>' for t in ["Your own prices","$0 monthly fee","Rider on Ready","Paid to your bank"]) + '</div>')
emit("2026-12-11", "1-stores-1000", lambda H: bold(H, LIME, NAVY, BLUE, "For Edmonton shops",
    "Holiday rush<br>starts now.", CAL, "bringya.ca/business",
    [("wrapped_gift",700,360 if H<1500 else 420,200,8),("shopping_bags",880,250 if H<1500 else 320,170,-6)], card_w=640 if H<1500 else 640))

emit("2026-12-11", "2-customers-1200", lambda H: bold(H, NAVY, "#fff", BLUE, "Friday night in",
    "Stay in.<br>We'll bring it.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:12px">From local Edmonton spots</div>'
    '<div style="font-size:30px;font-weight:800;line-height:1.25">Food, snacks, groceries and essentials, delivered across town.</div>'
    '<div style="display:flex;gap:12px;margin-top:18px;flex-wrap:wrap"><span style="background:#DDFB33;border-radius:14px;padding:12px 16px;font-size:24px;font-weight:800">Starting from $9.99</span><span style="background:#F4F7FF;border-radius:14px;padding:12px 16px;font-size:24px;font-weight:700">Live tracking</span></div>',
    "bringya.ca", [("pizza",660,-30,240,-10),("hamburger",850,240,190,8),("shopping_bags",680,420,180,-6)], card_w=580, sky="#fff"))

emit("2026-12-11", "3-riders-1800", lambda H: photo_hero(H, "edmonton-walterdale-bridge-night", "50% 55%", NAVY, "Ride with BringYa",
    "Evenings, weekends,<br>whenever suits you.",
    steps_html([("✓","Go online when you want","No fixed shifts"),("✓","See the payout first","Accept or decline"),
                ("✓","Tips mostly yours","Small platform fee"),("✓","Paid to your bank","Or Interac")], cols=1 if H>1500 else 2),
    "bringya.ca/become-a-rider", h1size=80))
print("built")
