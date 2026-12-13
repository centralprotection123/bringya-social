import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))
D = "2026-12-16"
emit(D, "1-stores-1000", lambda H: phone(H, LIGHT, NAVY, BLUE, "For Edmonton shops",
    "Your shop, in<br>their pocket.", "customer-home",
    ["Listed in the BringYa app", "Same-day delivery", "No monthly fee"], "bringya.ca/business", h1size=96))

def row(who, where, tag):
    return (f'<div style="display:flex;align-items:center;gap:16px;padding:16px 0;border-top:2px solid #EEF2FD">'
            f'<span style="flex:none;width:44px;height:44px;border-radius:50%;background:#DDFB33;display:flex;align-items:center;justify-content:center;font-size:24px">🎁</span>'
            f'<div style="flex:1"><b style="display:block;font-size:27px;font-weight:800;line-height:1.15">{who}</b><span style="font-size:20px;color:#5B6890;font-weight:500">{where}</span></div>'
            f'<span style="font-size:18px;font-weight:800;color:#154CFE;background:#EEF2FD;border-radius:10px;padding:8px 12px">{tag}</span></div>')
LIST = ('<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:6px">My gift drop-offs</div>'
        + row("Mom", "North side", "Delivered") + row("Office party", "Downtown", "On the way") + row("Neighbour", "Next street", "Booked")
        + '<div style="margin-top:14px;font-size:22px;font-weight:700">Same day · starting from $9.99</div>')
emit(D, "2-customers-1200", lambda H: bold(H, LIME, NAVY, BLUE, "9 days to Christmas",
    "Gift list,<br>sorted.", LIST, "bringya.ca",
    [("wrapped_gift",700,0,260,8),("package",860,330,170,-6)], card_w=600))
emit(D, "3-riders-1800", lambda H: photo_hero(H, "rider-on-scooter-checking-phone", "60% 30%", BLUE, "Ride with BringYa",
    "Free evening?<br>Tap to go online.",
    steps_html([("1","Get approved","Apply on bringya.ca"),("2","Go online","Whenever you choose"),("3","See the payout","Before you accept")], cols=1 if H>1500 else 3),
    "bringya.ca/become-a-rider", h1size=88))
print("built")
