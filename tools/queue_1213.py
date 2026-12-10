import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from postkit import *
R = pathlib.Path(__file__).parent.parent / "build"
def emit(date, name, fn):
    d = R / date; d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}-feed.html").write_text(fn(1350)); (d / f"{name}-tiktok.html").write_text(fn(1920))

MF = ('<div style="font-size:22px;font-weight:700;color:#154CFE;margin-bottom:14px">Myth vs fact</div>'
      '<div style="background:#F4F7FF;border-radius:16px;padding:16px 18px;margin-bottom:12px"><div style="font-size:18px;font-weight:800;color:#5B6890">MYTH</div><div style="font-size:26px;font-weight:700;text-decoration:line-through;text-decoration-color:#154CFE;color:#3C4A73">To deliver, you need your own drivers.</div></div>'
      '<div style="background:#DDFB33;border-radius:16px;padding:16px 18px"><div style="font-size:18px;font-weight:800">FACT</div><div style="font-size:26px;font-weight:800">BringYa riders deliver for you. Tap Ready and one is sent.</div></div>')
emit("2026-12-13", "1-stores-1000", lambda H: bold(H, NAVY, "#fff", BLUE, "For Edmonton shops",
    "No drivers?<br>No problem.", MF, "bringya.ca/business",
    [("motor_scooter",660,0,300,-4),("department_store",850,330,180,6),("package",660,480,190,-8)], card_w=580, sky="#fff"))

emit("2026-12-13", "2-customers-1200", lambda H: phone(H, LIME, NAVY, BLUE, "Cold Sunday?",
    "Stay warm.<br>Let the app run it.", "customer-home",
    ["Groceries", "Pharmacy items", "Send a parcel", "Starting from $9.99"], "bringya.ca",
    h1size=84, objects=[("snowflake",330,560,150,-10)]))

emit("2026-12-13", "3-riders-1800", lambda H: photo_hero(H, "courier-handing-package-at-door", "62% 30%", BLUE, "Ride with BringYa",
    "Every job,<br>step by step.",
    steps_html([("✓","Clear pickup & drop-off steps","Right in the app"),("✓","Photo proof at each stop","Plus a PIN at handoff"),
                ("✓","Earnings & rating in the app","Always up to date"),("✓","Paid to your bank","Or Interac")], cols=1 if H>1500 else 2),
    "bringya.ca/become-a-rider", h1size=90))
print("built")
