"""Dec 29 (Edmonton): 09:00 indoor air testing (headline over photo), 18:00 pile integrity test (ground section diagram)."""
import json, os, random, shutil
import samples_cte as S
def air():
    c=lambda n,a,b:f'<div style="flex:1;background:#fff;border-top:8px solid {S.BLUE};padding:22px 28px 24px"><div data-qa="text" style="font-family:H;font-size:36px;color:{S.BLUE};line-height:1.2">{n}</div><div data-qa="text" style="font-weight:700;font-size:34px;line-height:1.3;margin-top:4px;white-space:nowrap">{a}<br>{b}</div></div>'
    return S.page("Indoor air testing",f'''<div style="position:absolute;left:64px;top:222px"><h1 data-qa="text" style="font-size:106px">Still stuffy?<br><span style="color:{S.BLUE}">Test the air.</span></h1>
<div class="sub" data-qa="text" style="margin-top:8px">For offices, shops and shared buildings.</div></div>
<div class="ph" style="left:0;right:0;top:570px;height:600px;background-image:url({S.PH}cte-duct-ventilation-close.jpg);background-size:1080px auto;background-position:0 0"></div>
<div style="position:absolute;left:64px;right:64px;top:950px;display:flex;gap:24px;z-index:3">{c("First","Check the vents,","filters and leaks")}{c("Then","If complaints go on,","have the air tested")}</div>''')
def pit():
    R=random.Random(11); G=650; cx=250
    soil="".join(f'<circle cx="{R.uniform(0,1080):.0f}" cy="{R.uniform(G+14,1168):.0f}" r="{R.uniform(2,5):.1f}" fill="{R.choice(["#7a5c40","#6d5138","#9a7a59"])}"/>' for _ in range(420))
    # keep specks away from the words
    soil+=f'<rect x="430" y="{G+44}" width="586" height="436" fill="#fff"/>'
    pile=f'M{cx-75} 618H{cx+75}V905L{cx+44} 940V975L{cx+75} 1010V1130H{cx-75}V1010L{cx-44} 975V940L{cx-75} 905Z'
    down="".join(f'<path d="M{cx-52} {y}Q{cx} {y+34} {cx+52} {y}" fill="none" stroke="{S.BLUE}" stroke-width="9" stroke-linecap="round"/>' for y in (680,730,780))
    up=f'<path d="M{cx} 925V845M{cx-24} 868L{cx} 842L{cx+24} 868" fill="none" stroke="{S.INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    ring=f'<circle cx="{cx}" cy="957" r="78" fill="none" stroke="#F4C430" stroke-width="8" stroke-dasharray="20 13"/>'
    ham=f'<g transform="rotate(-14 {cx-20} 610)"><rect x="{cx-52}" y="536" width="50" height="74" fill="{S.INK}"/><rect x="{cx-2}" y="562" width="170" height="20" fill="#8A6A4B"/></g><rect x="{cx+36}" y="598" width="26" height="20" fill="{S.BLUE}"/>'
    row=lambda y,n,a,b:f'<div style="position:absolute;left:466px;top:{y}px;display:flex;gap:26px;align-items:center;color:{S.INK}"><div style="width:76px;height:76px;background:{S.BLUE};color:#fff;font-family:H;font-size:44px;display:flex;align-items:center;justify-content:center"><span data-qa="text">{n}</span></div><div><div data-qa="text" style="font-family:H;font-size:38px;line-height:1.2;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:600;font-size:32px;line-height:1.3;white-space:nowrap">{b}</div></div></div>'
    return S.page("Pile integrity testing",f'''<div style="position:absolute;left:64px;top:206px"><h1 data-qa="text" style="font-size:92px">Check the pile<br><span style="color:{S.BLUE}">you can’t see.</span></h1></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0"><rect x="0" y="{G}" width="1080" height="520" fill="#8A6A4B"/>{soil}<rect x="0" y="{G}" width="1080" height="10" fill="#5A4330"/>
<path d="{pile}" fill="#C9CED3"/>{down}{up}{ring}{ham}</svg>
<div class="sub" data-qa="text" style="position:absolute;left:466px;top:490px;font-size:35px;white-space:nowrap">A small hammer, one sensor<br>and an echo from below.</div>
{row(728,1,"Tap","A light hammer blow")}{row(866,2,"Travel","The wave runs down")}{row(1004,3,"Echo","Narrow spots reflect it")}''')
POSTS=[("2026-12-29/1-0900-indoor-air",air),("2026-12-29/2-1800-pile-integrity",pit)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
