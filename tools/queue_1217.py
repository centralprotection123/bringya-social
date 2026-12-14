import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))
D = "2026-12-17"
emit(D, "1-stores-1000", lambda H: bold(H, BLUE, "#fff", LIME, "Holiday rush",
    "More orders?<br>Riders handle it.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:14px">How it works for your shop</div>'
    + steps_html([("1","An order comes in","From customers across Edmonton"),("2","Pack it, tap Ready","A rider is sent only then"),("3","Delivered same day","Paid to your bank after delivery")]),
    "bringya.ca/business", [("package",660,0,280,-8),("motor_scooter",840,320,200,6),("stopwatch",680,500,170,-10)],
    h1size=100, card_w=580, sky="#fff"))
emit(D, "2-customers-1200", lambda H: phone(H, LIGHT, NAVY, LIME, "8 days to Christmas",
    "Shop local.<br>Stay home.", "customer-home",
    ["Gifts from local shops", "Groceries", "Pharmacy items", "Starting from $9.99"], "bringya.ca", h1size=100,
    objects=[("wrapped_gift",330,560,150,-10)]))
def ben(t, s):
    return (f'<div style="display:flex;gap:16px;align-items:center;padding:14px 0;border-top:2px solid #EEF2FD">'
            f'<span style="flex:none;width:40px;height:40px;border-radius:10px;background:#DDFB33;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:900;color:#0B1B4D">✓</span>'
            f'<div><b style="display:block;font-size:27px;font-weight:800;line-height:1.15">{t}</b><span style="font-size:20px;color:#5B6890;font-weight:500">{s}</span></div></div>')
BEN = ('<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:6px">Riding with BringYa</div>'
       + ben("Online when you want", "Rider mode in the same app") + ben("Payout shown first", "Accept or decline")
       + ben("Paid to your bank", "Or by Interac where set up"))
emit(D, "3-riders-1800", lambda H: bold(H, NAVY, "#fff", BLUE, "Ride with BringYa",
    "Holiday rush.<br>Ride it your way.", BEN, "bringya.ca/become-a-rider",
    [("motor_scooter",700,40,260,-4),("money_bag",860,360,170,8)], h1size=100, card_w=580, sky=BLUE))
print("built")
