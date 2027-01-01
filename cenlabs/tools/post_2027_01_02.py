"""Jan 2 (both business): on-site drug and alcohol testing for oil and gas (09:00) + VOC air testing for property managers (18:00).
Facts: settings r009, r011; cenlabs.ca/services/drug-screening (on-site/mobile testing at your workplace or job site);
cenlabs.ca/services/volatile-organic-compounds-vocs (sources: paints, furniture and carpets, printers; air sampling, lab analysis, report)."""
import json, os, shutil
from samples_cen import *
def oil(size):
    t = size == "tiktok"; img = f"{PH}cenlabs-oil-f.jpg"
    top, w, x = (430, 1300, -190) if t else (215, 1200, -100)
    hh = round(w * .653)
    back = f'''<div style="position:absolute;inset:0;background:{DEEP}"></div>
    <div class="photo" style="left:0;width:1080px;top:{top}px;height:{hh}px;background-image:url({img});background-size:{w}px auto;background-repeat:no-repeat;background-position:{x}px 0;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 34%,#000 90%,transparent 100%)"></div><div style="position:absolute;left:0;right:0;top:{top}px;height:{400 if t else 420}px;background:linear-gradient(180deg,rgba(35,35,63,.9) 0%,rgba(35,35,63,.68) 62%,rgba(35,35,63,0) 100%)"></div>'''
    st = "".join(f'<div style="flex:1;{"border-left:2px solid #CFE3F1;padding-left:26px" if i else ""}"><div data-qa="text" style="font-weight:900;font-size:{35 if t else 38}px;color:{INK};white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:30px;line-height:1.25;margin-top:4px">{b}</div></div>'
        for i, (a, b) in enumerate([("Where", "Your site or<br>yard location"), ("Who", "How many<br>people to test"), ("Why", "New hire, random,<br>post-incident")]))
    inner = header("Oil and gas", f"background:{BLUE};color:{DEEP}") + f'''
    <h1 data-qa="text" style="color:#fff;margin-top:{54 if t else 40}px;line-height:1.06;padding-bottom:18px">Crew far from the lab?<br><span style="color:#7CC0EA">We can test on site.</span></h1>
    <div class="sub" data-qa="text" style="color:#fff;font-weight:600">Drug and alcohol testing at your job site.</div>
    <div class="sp"></div>
    <div style="background:#fff;border-radius:24px;padding:28px 32px 30px;margin-bottom:{24 if t else 18}px"><div data-qa="text" style="font-weight:800;font-size:33px;margin-bottom:14px">To set it up, tell us:</div><div style="display:flex;gap:22px">{st}</div></div>''' + footer(f"background:{NAVY}")
    return page(size, back, inner, (90, 80))
def pill(x, y, w, s, px, py):
    return f'<line x1="{x+w/2}" y1="{y+30}" x2="{px}" y2="{py}" stroke="{DEEP}" stroke-width="4"/><circle cx="{px}" cy="{py}" r="10" fill="#fff" stroke="{DEEP}" stroke-width="5"/><rect x="{x}" y="{y}" width="{w}" height="62" rx="31" fill="#fff"/><text x="{x+w/2}" y="{y+43}" text-anchor="middle" font-family="D" font-weight="800" font-size="34" fill="{DEEP}">{s}</text>'
def voc(size):
    t = size == "tiktok"
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".55"/>' for x, y, r in [(70,150,7),(440,60,9),(470,170,6),(60,230,5),(395,130,5),(330,40,6),(480,260,8)]) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLUE}" opacity=".5"/>' for x, y, r in [(660,40,7),(900,70,8),(640,190,6),(905,200,6),(600,250,8),(860,30,5)])
    room = f'''<svg viewBox="0 0 952 490" style="width:100%;display:block;border-radius:30px;box-shadow:0 14px 40px rgba(35,35,63,.16)"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2A4A"/><stop offset="1" stop-color="{NAVY}"/></linearGradient><pattern id="c" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#8DB9D8"/><rect width="5" height="14" fill="#9CC5E1"/></pattern></defs>
    <rect width="952" height="362" fill="#DCEBF6"/><rect width="540" height="362" fill="{BLUE}"/><rect y="348" width="952" height="16" fill="#fff"/><rect y="364" width="952" height="126" fill="url(#c)"/>{dots}
    <g><path d="M590 133h28v42h-62v34" fill="none" stroke="#8A93A8" stroke-width="8" stroke-linejoin="round"/><rect x="490" y="112" width="102" height="42" rx="12" fill="#fff"/><rect x="490" y="112" width="102" height="42" rx="12" fill="{BLUE}" opacity=".45"/><rect x="546" y="205" width="20" height="70" rx="9" fill="{DEEP}"/></g>
    <ellipse cx="245" cy="420" rx="205" ry="12" fill="{DEEP}" opacity=".18"/><rect x="92" y="398" width="14" height="24" fill="#6E4F38"/><rect x="384" y="398" width="14" height="24" fill="#6E4F38"/>
    <rect x="82" y="236" width="326" height="130" rx="30" fill="url(#s)"/><rect x="108" y="310" width="136" height="54" rx="14" fill="#55557F"/><rect x="248" y="310" width="136" height="54" rx="14" fill="#55557F"/><rect x="60" y="296" width="56" height="108" rx="24" fill="{NAVY}"/><rect x="374" y="296" width="56" height="108" rx="24" fill="{NAVY}"/><rect x="100" y="360" width="290" height="44" rx="8" fill="{DEEP}"/>
    <ellipse cx="760" cy="420" rx="160" ry="10" fill="{DEEP}" opacity=".18"/><rect x="622" y="300" width="14" height="120" fill="#6E4F38"/><rect x="884" y="300" width="14" height="120" fill="#6E4F38"/><rect x="604" y="286" width="312" height="20" rx="6" fill="#8B6647"/>
    <rect x="712" y="176" width="100" height="44" fill="#fff" stroke="#C4D2DE" stroke-width="2"/><rect x="680" y="210" width="164" height="76" rx="12" fill="#F6F9FB" stroke="#AFC0CF" stroke-width="3"/><rect x="704" y="250" width="116" height="10" rx="5" fill="{DEEP}"/><rect x="800" y="224" width="26" height="12" rx="4" fill="{BLUE}"/>
    {pill(56, 34, 212, "Fresh paint", 330, 100)}{pill(112, 148, 250, "New furniture", 245, 262)}{pill(401, 412, 212, "New carpet", 360, 455)}{pill(700, 72, 150, "Printer", 762, 200)}</svg>'''
    back = f'<div style="position:absolute;inset:0;background:{SKY}"></div>'
    inner = header("Property managers") + f'''<div class="sp"></div>
    <h1 data-qa="text" style="line-height:1.06;padding-bottom:18px">Fresh paint. New carpet.<br><span style="color:{INK}">What’s in the air?</span></h1>
    <div style="margin:{26 if t else 14}px 0 {32 if t else 24}px">{room}</div>
    <div class="sub" data-qa="text">New finishes can release volatile organic<br>compounds (VOCs). We sample the air, test it<br>in the lab and report what we find.</div>
    <div class="sub" data-qa="text" style="font-weight:800;color:{INK};margin:{16 if t else 10}px 0 {40 if t else 24}px">Ask for a quote for your building.</div>''' + footer()
    return page(size, back, inner, (84, 76))
if __name__ == "__main__":
    P = [("1-0900-onsite-oil-gas", oil), ("2-1800-voc", voc)]
    print(json.dumps(render(P), indent=1))
    d = f"{ROOT}/cenlabs/posts/2027-01-02/"; os.makedirs(d, exist_ok=True)
    for n, _ in P:
        for s in ("feed", "tiktok"): shutil.copy(f"{OUT}{n}_{s}.jpg", f"{d}{n}-{s}.jpg")
