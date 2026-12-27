"""Dec 28 (Edmonton): 09:00 hazardous material survey (photo + card), 18:00 grout/mortar/shotcrete (section drawings)."""
import json, os, random, shutil
import samples_cte as S
def survey():
    c=lambda a,l:f'<div style="flex:1;padding:18px 0 0 {l}px;border-top:6px solid {S.BLUE}"><div data-qa="text" style="font-family:H;font-size:40px;line-height:1.2;white-space:nowrap">{a}</div></div>'
    return S.page("Hazardous materials",f'''<div class="ph" style="left:0;right:0;top:0;height:1170px;background-image:url({S.PH}cte-reno-interior-a.jpg);background-size:1080px auto;background-position:0 -145px"></div>
<div style="position:absolute;left:64px;right:64px;top:660px;bottom:212px;background:#fff"></div>
<div style="position:absolute;left:108px;right:108px;top:690px;z-index:3"><h1 data-qa="text" style="font-size:94px">Renovating?<br><span style="color:{S.BLUE}">Survey it first.</span></h1>
<div class="sub" data-qa="text" style="margin:6px 0 26px">Find out what’s in an older building<br>before the crew opens it up.</div>
<div style="display:flex;gap:26px">{c("Asbestos",0)}{c("Lead",0)}{c("Mould",0)}</div></div>''')
def mixes():
    R=random.Random(7); W,H=300,204
    specks=lambda x,y,w,h,n,c:"".join(f'<circle cx="{R.uniform(x+4,x+w-4):.0f}" cy="{R.uniform(y+4,y+h-4):.0f}" r="{R.uniform(1.5,4):.1f}" fill="{c}"/>' for _ in range(n))
    # steel column and base plate on grout, over a concrete footing
    grout=f'''<rect width="{W}" height="{H}" fill="#DDE3E9"/><rect x="0" y="140" width="{W}" height="64" fill="#A9ADB1"/>{specks(0,140,W,64,60,"#8f9498")}
<rect x="60" y="114" width="180" height="26" fill="{S.BLUE}"/><rect x="52" y="98" width="196" height="16" fill="{S.INK}"/>
<rect x="122" y="0" width="56" height="98" fill="#4A525A"/><rect x="144" y="0" width="12" height="98" fill="#6b747d"/>
{"".join(f'<rect x="{x}" y="80" width="12" height="96" fill="{S.INK}"/><rect x="{x-7}" y="84" width="26" height="14" fill="{S.INK}"/>' for x in (80,208))}'''
    # block wall with blue mortar joints
    b=""
    for r in range(4):
        for k in range(-1,4):
            b+=f'<rect x="{k*104+(52 if r%2 else 0)}" y="{r*53-2}" width="92" height="42" fill="#B7BBBE"/>'
    mortar=f'<rect width="{W}" height="{H}" fill="{S.BLUE}"/>{b}'
    # shotcrete layer with mesh on a soil slope
    shot=f'''<rect width="{W}" height="{H}" fill="#DDE3E9"/><path d="M0 0H120L210 {H}H0Z" fill="#8A6A4B"/><path d="M120 0H172L262 {H}H210Z" fill="{S.BLUE}"/>
<path d="M146 0L236 {H}" stroke="#fff" stroke-width="5"/>{"".join(f'<circle cx="{146+90*t:.0f}" cy="{H*t:.0f}" r="9" fill="#fff"/>' for t in (.1,.3,.5,.7,.9))}'''
    row=lambda svg,a,t:f'''<div style="display:flex;height:{H}px;background:#fff;margin-bottom:16px"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="flex:none">{svg}</svg>
<div style="padding-left:40px;display:flex;flex-direction:column;justify-content:center"><div data-qa="text" style="font-family:H;font-size:54px;line-height:1.2;color:{S.BLUE}">{a}</div><div data-qa="text" style="font-weight:600;font-size:35px;line-height:1.3;white-space:nowrap">{t}</div></div></div>'''
    return S.page("Concrete testing",f'''<div style="position:absolute;inset:0;background:{S.INK}"></div>
<div style="position:absolute;left:64px;top:226px"><h1 data-qa="text" style="color:#fff;font-size:86px">Testing doesn’t<br><span style="color:{S.PALE}">stop at the slab.</span></h1></div>
<div style="position:absolute;left:64px;right:64px;top:472px">{row(grout,"Grout","Under steel base plates")}{row(mortar,"Mortar","Between brick and block")}{row(shot,"Shotcrete","Sprayed on walls and slopes")}</div>''',tagst=f"background:{S.PALE};color:{S.INK}")
POSTS=[("2026-12-28/1-0900-survey",survey),("2026-12-28/2-1800-mixes",mixes)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
