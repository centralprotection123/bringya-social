import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))
D = "2026-12-19"
emit(D, "1-stores-1000", lambda H: phone(H, BLUE, "#fff", LIME, "Last Saturday before Christmas",
    "Weekend shoppers<br>are on their phones.", "customer-home",
    ["Show your gifts in the app", "Card payment at checkout", "Same-day delivery", "No monthly fee"], "bringya.ca/business", h1size=84))
def item(t, s):
    return (f'<div style="display:flex;gap:16px;align-items:center;padding:14px 0;border-top:2px solid #EEF2FD">'
            f'<span style="flex:none;width:40px;height:40px;border-radius:10px;background:#154CFE;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:900;color:#fff">✓</span>'
            f'<div><b style="display:block;font-size:27px;font-weight:800;line-height:1.15">{t}</b><span style="font-size:20px;color:#5B6890;font-weight:500">{s}</span></div></div>')
CARD = ('<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:6px">Saturday, sorted from home</div>'
        + item("Send a gift across town", "Tracked live, PIN at handoff") + item("Weekend groceries", "From local stores")
        + item("Pharmacy items", "Same day to your door")
        + '<div style="margin-top:14px"><span style="background:#DDFB33;border-radius:14px;padding:12px 16px;font-size:24px;font-weight:800">Starting from $9.99</span></div>')
emit(D, "2-customers-1200", lambda H: bold(H, LIME, NAVY, BLUE, "6 days to Christmas",
    "Skip the mall<br>parking lot.", CARD, "bringya.ca",
    [("automobile",680,0,260,-6),("shopping_bags",860,320,180,8),("wrapped_gift",690,500,170,-8)], card_w=600))
emit(D, "3-riders-1800", lambda H: photo_hero(H, "courier-hands-boxes-to-woman-at-door", "50% 35%", BLUE, "Ride with BringYa",
    "Busy Saturday?<br>Ride your way.",
    steps_html([("1","Get approved","Apply on bringya.ca"),("2","Go online","Whenever you choose"),("3","See the payout","Before you accept")], cols=1 if H>1500 else 3),
    "bringya.ca/become-a-rider", h1size=88))
print("built")
