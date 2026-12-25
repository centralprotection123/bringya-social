"""Dec 26 18:00 (Edmonton): helpful holiday checklist, no selling."""
import json, os, shutil
import samples_cte as S
def restart():
    items=[("Walk the site","Note what changed over the break"),("Clear snow and ice","Gates, walkways and work areas"),("Confirm the dates","Pours, deliveries, rig arrival"),("Pull the paperwork","Latest drawings and specs"),("Line up your people","Crew, trades and testing")]
    rows="".join(f'''<div style="display:flex;height:126px;background:#fff;margin-bottom:12px"><div style="width:126px;flex:none;background:{S.BLUE if i%2==0 else S.DEEP};color:#fff;display:flex;align-items:center;justify-content:center"><div data-qa="text" style="font-family:H;font-size:64px;line-height:1.2">{i+1}</div></div>
<div style="padding-left:34px;display:flex;flex-direction:column;justify-content:center"><div data-qa="text" style="font-weight:800;font-size:40px;line-height:1.2;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:32px;line-height:1.3;white-space:nowrap;color:#4A525A">{b}</div></div></div>''' for i,(a,b) in enumerate(items))
    return S.page("Site checklist",f'''<div style="position:absolute;left:64px;top:216px"><h1 data-qa="text" style="font-size:88px">Back on site soon?<br><span style="color:{S.BLUE}">Five things first.</span></h1></div>
<div style="position:absolute;left:64px;right:64px;top:454px">{rows}</div>''')
POSTS=[("2026-12-26/2-1800-site-restart",restart)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
