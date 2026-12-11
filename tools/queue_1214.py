import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))

def todo(items):
    return "".join(f'<div style="display:flex;gap:16px;align-items:center;padding:14px 0;border-top:2px solid #EEF2FD"><span style="flex:none;width:40px;height:40px;border-radius:10px;border:3px solid #154CFE;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:900;color:#154CFE">✓</span><div><b style="display:block;font-size:27px;font-weight:800;line-height:1.15">{t}</b><span style="font-size:20px;color:#5B6890;font-weight:500">{s}</span></div></div>' for t, s in items)

emit("2026-12-14", "1-stores-1000", lambda H: bold(H, LIGHT, NAVY, BLUE, "11 days to Christmas",
    "Your holiday<br>shop checklist.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:6px">Get ready on BringYa</div>' +
    todo([("Gift items listed","Photos, prices, sections"),("Holiday hours set","Pause anytime"),("Big catalogue?","Import from a spreadsheet"),("Delivery sorted","Tap Ready, a rider comes")]),
    "bringya.ca/business", [("wrapped_gift",680,0,260,8),("shopping_bags",860,330,170,-6),("stopwatch",680,500,170,-10)], card_w=580))

emit("2026-12-14", "2-customers-1200", lambda H: bold(H, BLUE, "#fff", LIME, "Monday morning",
    "Laptop still<br>at home?",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:12px">Send it across Edmonton today</div>'
    '<div style="font-size:30px;font-weight:800;line-height:1.25">Book a pickup at home, track it live, and get it at work with a PIN handoff.</div>'
    '<div style="display:flex;gap:12px;margin-top:18px;flex-wrap:wrap"><span style="background:#DDFB33;border-radius:14px;padding:12px 16px;font-size:24px;font-weight:800">Starting from $9.99</span><span style="background:#F4F7FF;border-radius:14px;padding:12px 16px;font-size:24px;font-weight:700">Up to 15 kg</span></div>',
    "bringya.ca", [("package",660,0,280,-8),("stopwatch",860,320,170,10),("house",680,480,190,-6)], card_w=580, sky="#fff"))

days = "Mon Tue Wed Thu Fri Sat Sun".split()
blocks = {0:[(10,30,"#154CFE","9am")],2:[(55,35,"#154CFE","5pm")],4:[(55,35,"#154CFE","5pm")],5:[(15,45,"#0B1B4D","10am")]}
grid = "".join(f'<div style="text-align:center;font-size:18px;font-weight:700;color:#5B6890">{d}</div>' for d in days)
grid += "".join('<div style="position:relative;height:250px;background:#F4F7FF;border-radius:12px">' + "".join(
    f'<div style="position:absolute;left:4px;right:4px;top:{t}%;height:{h}%;border-radius:8px;background:{c};color:#fff;font-size:15px;font-weight:800;text-align:center;padding-top:6px">{l}</div>' for t,h,c,l in blocks.get(i,[])) + '</div>' for i in range(7))
PLAN = ('<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px"><b style="font-size:30px;font-weight:800">My week</b><span style="font-size:20px;color:#5B6890;font-weight:600">Online when I choose</span></div>'
        f'<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px">{grid}</div>'
        '<div style="margin-top:16px;font-size:22px;font-weight:600;color:#3C4A73">See every payout before you accept.</div>')
emit("2026-12-14", "3-riders-1800", lambda H: bold(H, LIME, NAVY, NAVY, "Ride with BringYa",
    "New week.<br>Pick your hours.", PLAN, "bringya.ca/become-a-rider",
    [("motor_scooter",740,380 if H<1500 else 470,250,-4)], card_w=640 if H<1500 else 640))
print("built")
