import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build" / "ads-launch"
def emit(name, fn):
    R.mkdir(parents=True, exist_ok=True)
    (R / f"{name}-feed.html").write_text(fn(1350)); (R / f"{name}-story.html").write_text(fn(1920))
PRICE = ('<div style="display:flex;gap:26px;align-items:center;flex-wrap:wrap"><div style="background:#DDFB33;border-radius:20px;padding:18px 24px"><div style="font-size:20px;font-weight:700">Starting from</div><div style="font-size:60px;font-weight:900;letter-spacing:-.03em;line-height:1">$9.99</div></div>'
         '<div style="flex:1;min-width:300px;font-size:27px;font-weight:600;line-height:1.35;color:#3C4A73">{t}</div></div>')
def chk(t, s, c="#154CFE", ic="#fff"):
    return (f'<div style="display:flex;gap:16px;align-items:center;padding:14px 0;border-top:2px solid #EEF2FD">'
            f'<span style="flex:none;width:40px;height:40px;border-radius:10px;background:{c};display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:900;color:{ic}">✓</span>'
            f'<div><b style="display:block;font-size:27px;font-weight:800;line-height:1.15">{t}</b><span style="font-size:20px;color:#5B6890;font-weight:500">{s}</span></div></div>')
# A: lead ad, emotional
emit("A-gift-emotional", lambda H: photo_hero(H, "courier-hands-box-to-woman-at-door", "55% 40%", NAVY, "Same day across Edmonton",
    "Can't make it over?<br>Your gift can.", PRICE.format(t="Tracked live on a map. PIN at handoff, so it's never left on the porch."),
    "bringya.ca", h1size=86))
# B: lead ad, practical
emit("B-gift-practical", lambda H: bold(H, BLUE, "#fff", LIME, "Same day across Edmonton",
    "A gift across<br>town. Today.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:6px">Send it with BringYa</div>'
    + chk("Price shown upfront", "Starting from $9.99") + chk("Live GPS tracking", "Share the link with them")
    + chk("PIN at every handoff", "Photo proof at drop-off"),
    "bringya.ca", [("wrapped_gift",680,0,270,8),("stopwatch",870,330,170,-8),("package",690,500,190,-6)], card_w=580, sky="#fff"))
# C: forgot something
emit("C-forgot", lambda H: bold(H, LIME, NAVY, BLUE, "Picked up ASAP",
    "Forgot it?<br>We'll bring it.",
    '<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:6px">Left at home, needed at work</div>'
    + chk("Keys, charger, laptop", "Up to 15 kg") + chk("Documents, ID, lunch", "Door to door, same day")
    + '<div style="margin-top:14px"><span style="background:#DDFB33;border-radius:14px;padding:12px 16px;font-size:24px;font-weight:800">Starting from $9.99</span></div>',
    "bringya.ca", [("house",680,0,250,-6),("mobile_phone",880,320,160,10),("package",690,490,190,-8)], card_w=600))
# D: florists and gift shops (B2B)
emit("D-florist-b2b", lambda H: photo_hero(H, "florist-hands-bouquet-to-customer", "50% 30%", BLUE, "For Edmonton florists & gift shops",
    "Their flowers.<br>Delivered today.",
    steps_html([("✓","Customers order in the app","BringYa Shops, web and mobile"),("✓","Tap Ready when packed","A rider is sent only then"),
                ("✓","Same-day, PIN at handoff","Photo proof every time"),("✓","No monthly fee","Paid to your bank")], cols=1 if H>1500 else 2),
    "bringya.ca/business", h1size=84))
print("built")
