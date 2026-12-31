"""Jan 1 (Edmonton): 09:00 New Year greeting (2027 cut from road layers), 18:00 cold stress "umbles" tip (big type on deep blue). No selling."""
import json, os, random, math, shutil
import samples_cte as S
def newyear():
    R=random.Random(27); Y0,Y1=560,960
    wave=lambda y,a,p:[(x,y+a*math.sin(x/170+p)) for x in range(0,1081,30)]
    def poly(top,bot,c): return f'<polygon points="{" ".join(f"{x},{y:.0f}" for x,y in top+bot[::-1])}" fill="{c}"/>'
    a,b,c,d=wave(Y0-20,0,0),wave(655,5,1),wave(790,9,2.4),wave(Y1+30,0,0)
    s=poly(a,b,"#2B2E32")+poly(b,c,"#A9ADB1")+poly(c,d,"#8A6A4B")
    for _ in range(1500):
        x,y,r=R.uniform(0,1080),R.uniform(Y0,645),R.uniform(2,5); s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{R.choice(["#3d4248","#4a5057","#1c1f22"])}"/>'
    for _ in range(620):
        x,y,r=R.uniform(0,1080),R.uniform(676,768),R.uniform(7,15); k=R.randint(5,7)
        p=" ".join(f"{x+r*R.uniform(.75,1.1)*math.cos(6.283*i/k):.0f},{y+r*.8*R.uniform(.75,1.1)*math.sin(6.283*i/k):.0f}" for i in range(k))
        s+=f'<polygon points="{p}" fill="{R.choice(["#8f9498","#c3c7ca","#b7bbbe","#9ba0a4"])}"/>'
    for _ in range(1300):
        x,y,r=R.uniform(0,1080),R.uniform(806,Y1+20),R.uniform(2,6); s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{R.choice(["#7a5c40","#9a7a59","#6d5138"])}"/>'
    return S.page("January 1, 2027",f'''<div style="position:absolute;left:64px;top:252px"><h1 data-qa="text" style="font-size:78px;line-height:1.14;white-space:nowrap">Happy New Year.<br><span style="color:{S.BLUE}">Here’s to solid ground.</span></h1></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0"><defs><clipPath id="t"><text transform="translate(0 950) scale(1 1.3)" x="56" y="0" font-family="H" font-size="430" textLength="968" lengthAdjust="spacingAndGlyphs">2027</text></clipPath></defs><g clip-path="url(#t)">{s}</g></svg>
<div data-qa="text" style="position:absolute;left:64px;top:1010px;font-weight:600;font-size:38px;line-height:1.36">To every crew building Alberta and northern BC:<br>have a safe, steady year.</div>''')
def umbles():
    row=lambda a,b:f'<div style="display:flex;justify-content:space-between;align-items:center;border-top:3px solid rgba(255,255,255,.28);height:118px"><div data-qa="text" style="font-family:H;font-size:74px;letter-spacing:-1.5px;color:{S.PALE};white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:600;font-size:34px;color:#fff;text-align:right;white-space:nowrap">{b}</div></div>'
    return S.page("Cold weather tip",f'''<div style="position:absolute;inset:0;background:{S.DEEP}"></div>
<div style="position:absolute;left:64px;top:236px"><h1 data-qa="text" style="color:#fff;font-size:80px;white-space:nowrap">Working in the cold?<br>Watch for these.</h1></div>
<div style="position:absolute;left:64px;right:64px;top:440px">{row("Stumbles","Unsteady on their feet")}{row("Mumbles","Words come out slurred")}{row("Fumbles","Hands stop cooperating")}{row("Grumbles","Not acting like themselves")}</div>
<div style="position:absolute;left:64px;right:64px;top:942px;background:#fff;padding:26px 32px 28px"><div data-qa="text" style="font-weight:800;font-size:38px;color:{S.INK};white-space:nowrap">See one? Get them somewhere warm.</div><div data-qa="text" style="font-weight:600;font-size:34px;color:{S.INK};white-space:nowrap;margin-top:8px">Confused, or shivering has stopped? Call 911.</div></div>''',tagst=f"background:#fff;color:{S.INK}")
POSTS=[("2027-01-01/1-0900-new-year",newyear),("2027-01-01/2-1800-cold-umbles",umbles)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
