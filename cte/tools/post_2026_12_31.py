"""Dec 31 (Edmonton): 09:00 well water iron stains (photo + white panel), 18:00 cylinder strength at 28 days (calendar)."""
import datetime as D, json, os, shutil
import samples_cte as S
def iron():
    row=lambda c,a,b:f'<div style="flex:1;display:flex;gap:20px;border-top:3px solid #D5DBE1;padding-top:20px"><div style="width:20px;background:{c};flex:none"></div><div><div data-qa="text" style="font-weight:800;font-size:34px;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:32px;margin-top:4px;white-space:nowrap">{b}</div></div></div>'
    return S.page("Well water testing",f'''<div style="position:absolute;inset:0;background:#fff"></div><div style="position:absolute;left:0;right:0;top:0;height:182px;background:{S.DEEP}"></div>
<div class="ph" style="left:0;right:0;top:182px;height:610px;background-image:url({S.PH}cte-tap-b.jpg);background-size:1080px auto;background-position:0 -42px"></div>
<div class="col" style="bottom:206px"><h1 data-qa="text" style="font-size:94px;white-space:nowrap">Orange stains?<br><span style="color:{S.BLUE}">Test for iron.</span></h1>
<div style="display:flex;gap:30px;margin-top:12px">{row("#D9822B","Orange or brown","Often iron")}{row("#B9C1C9","White crust","Often hard water")}</div></div>''',tagst=f"background:#fff;color:{S.INK}")
def day28():
    d0=D.date(2027,1,4); W=960/7; H=92; X=64; Y=540
    hi={0:(S.INK,"#fff"),7:(S.PALE,S.INK),28:(S.BLUE,"#fff")}; g=""
    for i,n in enumerate(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]):
        g+=f'<div data-qa="text" style="position:absolute;left:{X+i*W}px;top:{Y-54}px;width:{W-8}px;text-align:center;font-weight:700;font-size:30px;color:{S.INK}">{n}</div>'
    for k in range(35):
        d=d0+D.timedelta(k); b,c=hi.get(k,("#fff","#69727C")); big=k in hi
        g+=f'<div style="position:absolute;left:{X+k%7*W}px;top:{Y+k//7*H}px;width:{W-8}px;height:{H-8}px;background:{b};color:{c};display:flex;align-items:center;justify-content:center"><div data-qa="text" style="{"font-family:H;font-size:32px" if big else "font-weight:600;font-size:32px"};white-space:nowrap">{d.strftime("%b ")+str(d.day) if big or d.day==1 else d.day}</div></div>'
    it=lambda c,a,b:f'<div style="flex:1;border-top:12px solid {c};padding-top:14px"><div data-qa="text" style="font-family:H;font-size:38px;line-height:1.2;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:600;font-size:31px;margin-top:2px;white-space:nowrap">{b}</div></div>'
    return S.page("Concrete testing",f'''<div style="position:absolute;left:64px;top:222px"><h1 data-qa="text" style="font-size:90px;white-space:nowrap">First pour of 2027?<br><span style="color:{S.BLUE}">Mark day 28.</span></h1></div>{g}
<div style="position:absolute;left:64px;right:64px;top:1024px;display:flex;gap:28px">{it(S.INK,"Pour day","Make cylinders")}{it(S.PALE,"Day 7","Early check")}{it(S.BLUE,"Day 28","Strength test")}</div>''')
POSTS=[("2026-12-31/1-0900-well-water-iron",iron),("2026-12-31/2-1800-day-28",day28)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
