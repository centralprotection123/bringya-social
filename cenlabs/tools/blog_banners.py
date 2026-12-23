"""Blog featured images 1200x630 for cenlabs.ca. File name cenlabs-blog-<key>.jpg matches the calendar's Banner column."""
import os, json
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../.."); OUT=R+"/cenlabs/blog/"
F="/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf"
B=[("drug-alcohol","Drug & alcohol<br>testing","test-tubes-hands","55% 50%"),
("health","Worker<br>health tests","worker-woman-n95","50% 20%"),
("asbestos","Asbestos<br>testing","microscope-gloves-slide","50% 50%"),
("air","Indoor air<br>testing","office-colleagues","50% 40%"),
("exposure","Dust & fume<br>exposure","welder-smoke","42% 50%"),
("water","Water<br>testing","water-pipette","62% 50%"),
("soil","Soil<br>testing","soil-hands","50% 38%"),
("materials","Material<br>testing","concrete-test","45% 50%"),
("noise","Noise &<br>hearing","worker-earmuffs","50% 32%"),
("general","Lab & workplace<br>testing","microscope-woman","42% 50%")]
def html(t,p,pos): return f'''<meta charset=utf-8><style>@font-face{{font-family:D;src:url("file://{F}");font-weight:100 1000}}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;overflow:hidden;position:relative;font-family:D;background:#23233F;color:#fff}}
.p{{position:absolute;left:570px;right:0;top:0;bottom:0;background:url("file://{R}/brand/photos/cenlabs-{p}.jpg") {pos}/cover}}
.l{{position:absolute;left:60px;top:56px;background:#fff;border-radius:16px;padding:16px 20px}}.l img{{width:270px;display:block}}
h1{{position:absolute;left:60px;top:228px;font-weight:900;font-size:62px;line-height:1.06;letter-spacing:-1.6px;white-space:nowrap}}
.s{{position:absolute;left:60px;bottom:62px;font-weight:600;font-size:27px;line-height:1.45;color:#CFE3F1}}.s b{{color:#fff;font-weight:800}}
.b{{position:absolute;left:570px;top:0;bottom:0;width:10px;background:#469BD2}}</style>
<div class=p></div><div class=b></div><div class=l><img src="file://{R}/cenlabs/brand/cenlabs-logo.png"></div><h1>{t}</h1><div class=s>Edmonton &middot; Calgary<br><b>cenlabs.ca</b></div>'''
with sync_playwright() as pw:
    b=pw.chromium.launch(); g=b.new_page(viewport={"width":1200,"height":630})
    for k,t,p,pos in B:
        h="/tmp/cenb.html"; open(h,"w").write(html(t,p,pos)); g.goto("file://"+h); g.wait_for_timeout(300)
        r=g.evaluate("(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('h1'));return r.getBoundingClientRect().right})()")
        print(k,round(r),"OK" if r<550 else "OVERFLOW"); g.screenshot(path=f"{OUT}cenlabs-blog-{k}.jpg",type="jpeg",quality=88)
    b.close()
