import os
FONTS='<link href="https://fonts.googleapis.com/css2?family=Besley:ital,wght@0,500;0,600;1,400&family=Schibsted+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">'
BASE='''<!doctype html><html><head><meta charset="utf-8">%s<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--stage:#07182e;--ink:#0a2240;--paper:#f3f5f8;--flame:#f5793b;--flame-d:#d9581b;--mist:#9fb0c6}
body{width:%dpx;height:%dpx;overflow:hidden;font-family:'Schibsted Grotesk',Arial,sans-serif}
.serif{font-family:'Besley',Georgia,serif}
</style></head><body>%s</body></html>'''
def page(name,w,h,body):
    open(name+'.html','w',encoding='utf8').write(BASE%(FONTS,w,h,body))

# 1. six steps
steps=[("Name the problem","your talk solves, and who has it"),("Build the list","of events whose audience has it"),
       ("Find the person","who chooses the speakers"),("Pitch early","about ten months before the event"),
       ("Have proof ready","recording, one sheet, website"),("Follow up","then run it again next month")]
xs=[110+i*196 for i in range(6)]
nodes=''.join(f'''<div style="position:absolute;left:{x-80}px;top:196px;width:160px;text-align:center">
<div class="serif" style="width:64px;height:64px;margin:0 auto;border-radius:50%;background:{'#f5793b' if i==3 else '#0d2a4d'};border:2px solid {'#f5793b' if i==3 else '#2a4a72'};color:{'#07182e' if i==3 else '#f3f5f8'};font-size:30px;line-height:60px;font-weight:600">{i+1}</div>
<div style="margin-top:22px;color:#f3f5f8;font-size:21px;font-weight:600;line-height:1.2">{t}</div>
<div style="margin-top:8px;color:#9fb0c6;font-size:16px;line-height:1.35">{d}</div></div>''' for i,(x,(t,d)) in enumerate(zip(xs,steps)))
page('six-steps',1200,470,f'''<div style="position:relative;width:1200px;height:470px;background:radial-gradient(ellipse 60% 70% at 50% -10%,#163a66 0%,#07182e 62%)">
<div class="serif" style="position:absolute;left:60px;top:60px;color:#f3f5f8;font-size:40px;font-weight:500;line-height:1.15">Six steps from &ldquo;nobody knows me&rdquo; to booked</div>
<div style="position:absolute;left:110px;top:226px;width:980px;height:4px;background:linear-gradient(90deg,#2a4a72,#f5793b 55%,#2a4a72);border-radius:2px"></div>
{nodes}
<div style="position:absolute;left:60px;bottom:30px;color:#6f85a3;font-size:14px">scaledleverage.com</div></div>''')

# 2. fan-out
states=['TX','CA','FL','OH','NY','GA','AZ','PA']
sx=[120+i*137 for i in range(8)]
lines=''.join(f'<line x1="600" y1="178" x2="{x}" y2="318" stroke="#2a4a72" stroke-width="2"/>' for x in sx)
lines+=''.join(f'<line x1="{x}" y1="362" x2="{x}" y2="420" stroke="#2a4a72" stroke-width="2"/>' for x in sx)
chips=''.join(f'''<div style="position:absolute;left:{x-60}px;top:318px;width:120px;height:44px;border-radius:8px;background:#0d2a4d;border:2px solid #f5793b;color:#f3f5f8;text-align:center;font-size:15px;font-weight:600;line-height:40px">{s} chapter</div>
<div style="position:absolute;left:{x-64}px;top:420px;width:128px;text-align:center;color:#c9d4e2;font-size:14px;line-height:1.5">Annual conference<br>Regional meetings<br>Education days</div>''' for x,s in zip(sx,states))
page('association-fan-out',1200,640,f'''<div style="position:relative;width:1200px;height:640px;background:radial-gradient(ellipse 55% 60% at 50% 0%,#163a66 0%,#07182e 65%)">
<svg width="1200" height="640" style="position:absolute;left:0;top:0">{lines}</svg>
<div class="serif" style="position:absolute;left:60px;top:34px;color:#f3f5f8;font-size:34px;font-weight:500">One association, dozens of stages</div>
<div style="position:absolute;left:430px;top:108px;width:340px;height:70px;border-radius:10px;background:#f3f5f8;text-align:center;padding-top:10px">
<div class="serif" style="color:#0a2240;font-size:24px;font-weight:600">National association</div>
<div style="color:#4a5f7a;font-size:15px">one main stage, famous names</div></div>
<div style="position:absolute;left:60px;top:82px;color:#9fb0c6;font-size:16px;line-height:1.45">Each state chapter runs its own events,<br>with its own program chair.</div>
{chips}
<div style="position:absolute;left:0;right:0;bottom:56px;text-align:center;color:#9fb0c6;font-size:17px">&hellip; and dozens more chapters, with smaller rooms and program chairs who are far easier to reach.</div>
<div style="position:absolute;left:60px;bottom:22px;color:#6f85a3;font-size:14px">Illustration. Chapter names are examples.</div>
<div style="position:absolute;right:60px;bottom:22px;color:#6f85a3;font-size:14px">scaledleverage.com</div></div>''')

# 3. fee tiers (paper)
tiers=[("Entry-level",1500,5000,"$1,500 to $5,000"),("Mid-range",5000,15000,"$5,000 to $15,000"),
       ("Professional",15000,30000,"$15,000 to $30,000"),("Celebrity",30000,100000,"$30,000 to $100,000+")]
X0,X1,VMAX=250,1110,110000
sc=lambda v:X0+(X1-X0)*v/VMAX
grid=''.join(f'<line x1="{sc(v)}" y1="150" x2="{sc(v)}" y2="452" stroke="#d5dce6" stroke-width="1"/><text x="{sc(v)}" y="478" text-anchor="middle" font-size="15" fill="#4a5f7a" font-family="Schibsted Grotesk,Arial">{'$0' if v==0 else '$'+str(v//1000)+'k'}</text>' for v in (0,25000,50000,75000,100000))
bars=''
for i,(n,a,b,l) in enumerate(tiers):
    y=176+i*74
    x1,x2=sc(a),sc(b)
    w=max(x2-x1,6)
    bars+=f'<text x="60" y="{y+20}" font-size="19" font-weight="600" fill="#0a2240" font-family="Schibsted Grotesk,Arial">{n}</text>'
    if n=="Celebrity":
        bars+=f'<rect x="{x1}" y="{y}" width="{sc(110000)-x1}" height="28" rx="4" fill="url(#fade)"/>'
        bars+=f'<text x="{x1}" y="{y-10}" font-size="16" fill="#0a2240" font-family="Schibsted Grotesk,Arial">{l}</text>'
    else:
        bars+=f'<rect x="{x1}" y="{y}" width="{w}" height="28" rx="4" fill="#d9581b"/>'
        bars+=f'<text x="{x2+14}" y="{y+20}" font-size="16" fill="#0a2240" font-family="Schibsted Grotesk,Arial">{l}</text>'
page('keynote-fee-tiers',1200,560,f'''<div style="position:relative;width:1200px;height:560px;background:#f3f5f8">
<div class="serif" style="position:absolute;left:60px;top:50px;color:#0a2240;font-size:34px;font-weight:500">What one keynote pays, in US dollars</div>
<svg width="1200" height="560" style="position:absolute;left:0;top:0"><defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#d9581b"/><stop offset=".82" stop-color="#d9581b"/><stop offset="1" stop-color="#d9581b" stop-opacity="0"/></linearGradient></defs>{grid}{bars}</svg>
<div style="position:absolute;left:60px;bottom:26px;color:#4a5f7a;font-size:14px">Source: National Speakers Bureau, keynote speaker cost guide, 2026. Planning ranges published by the bureau, not survey data.</div>
<div style="position:absolute;right:60px;bottom:26px;color:#4a5f7a;font-size:14px">scaledleverage.com</div></div>''')
print('ok')

# ---------- phone versions (720 wide, larger type) ----------
rows=''.join(f'''<div style="display:flex;gap:26px;align-items:flex-start;margin-top:{0 if i==0 else 34}px">
<div class="serif" style="flex:none;width:72px;height:72px;border-radius:50%;background:{'#f5793b' if i==3 else '#0d2a4d'};border:2px solid {'#f5793b' if i==3 else '#2a4a72'};color:{'#07182e' if i==3 else '#f3f5f8'};font-size:34px;line-height:68px;text-align:center;font-weight:600">{i+1}</div>
<div style="padding-top:6px"><div style="color:#f3f5f8;font-size:32px;font-weight:600;line-height:1.15">{t}</div><div style="margin-top:6px;color:#9fb0c6;font-size:26px;line-height:1.3">{d}</div></div></div>''' for i,(t,d) in enumerate(steps))
page('six-steps-m',720,1080,f'''<div style="position:relative;width:720px;height:1080px;padding:56px 48px;background:radial-gradient(ellipse 80% 50% at 50% -5%,#163a66 0%,#07182e 65%)">
<div class="serif" style="margin:0 0 48px;color:#f3f5f8;font-size:46px;font-weight:500;line-height:1.12">Six steps from &ldquo;nobody knows me&rdquo; to booked</div>
<div style="position:absolute;left:83px;top:300px;width:3px;height:640px;background:linear-gradient(#2a4a72,#f5793b 50%,#2a4a72)"></div>
<div style="position:relative">{rows}</div></div>''')

ms=['TX','CA','FL','OH','NY','GA']
mpos=[(60+(i%2)*330, 350+(i//2)*180) for i in range(6)]
mlines=''.join(f'<line x1="360" y1="276" x2="{x+135}" y2="{y}" stroke="#2a4a72" stroke-width="2"/>' for x,y in mpos)
mchips=''.join(f'''<div style="position:absolute;left:{x}px;top:{y}px;width:270px;height:58px;border-radius:10px;background:#0d2a4d;border:2px solid #f5793b;color:#f3f5f8;text-align:center;font-size:25px;font-weight:600;line-height:54px">{s} chapter</div>
<div style="position:absolute;left:{x}px;top:{y+68}px;width:270px;text-align:center;color:#c9d4e2;font-size:21px;line-height:1.35">Annual conference<br>Regional meetings</div>''' for (x,y),s in zip(mpos,ms))
page('association-fan-out-m',720,1060,f'''<div style="position:relative;width:720px;height:1060px;background:radial-gradient(ellipse 80% 45% at 50% 0%,#163a66 0%,#07182e 65%)">
<svg width="720" height="1060" style="position:absolute;left:0;top:0">{mlines}</svg>
<div class="serif" style="position:absolute;left:48px;top:44px;right:48px;color:#f3f5f8;font-size:42px;font-weight:500;line-height:1.1">One association, dozens of stages</div>
<div style="position:absolute;left:160px;top:176px;width:400px;height:100px;border-radius:12px;background:#f3f5f8;text-align:center;padding-top:14px">
<div class="serif" style="color:#0a2240;font-size:32px;font-weight:600">National association</div>
<div style="color:#4a5f7a;font-size:21px">one main stage, famous names</div></div>
{mchips}
<div style="position:absolute;left:48px;right:48px;top:920px;text-align:center;color:#9fb0c6;font-size:23px;line-height:1.4">&hellip; and dozens more chapters, each with its own program chair.</div>
<div style="position:absolute;left:48px;bottom:26px;color:#6f85a3;font-size:18px">Illustration. Chapter names are examples.</div></div>''')

MX0,MX1,MV=48,672,110000
msc=lambda v:MX0+(MX1-MX0)*v/MV
mbars=''
for i,(n,a,b,l) in enumerate(tiers):
    y=250+i*150
    x1=msc(a); x2=msc(b)
    mbars+=f'<text x="48" y="{y-16}" font-size="27" font-weight="600" fill="#0a2240" font-family="Schibsted Grotesk,Arial">{n}</text><text x="672" y="{y-16}" text-anchor="end" font-size="25" fill="#0a2240" font-family="Schibsted Grotesk,Arial">{l}</text>'
    mbars+=f'<rect x="48" y="{y}" width="624" height="34" rx="4" fill="#e3e8ef"/>'
    if n=="Celebrity": mbars+=f'<rect x="{x1}" y="{y}" width="{msc(110000)-x1}" height="34" rx="4" fill="url(#fade2)"/>'
    else: mbars+=f'<rect x="{x1}" y="{y}" width="{max(x2-x1,8)}" height="34" rx="4" fill="#d9581b"/>'
mticks=''.join(f'<text x="{msc(v)}" y="{870}" text-anchor="{"start" if v==0 else "middle"}" font-size="21" fill="#4a5f7a" font-family="Schibsted Grotesk,Arial">{"$0" if v==0 else "$"+str(v//1000)+"k"}</text>' for v in (0,50000,100000))
page('keynote-fee-tiers-m',720,1000,f'''<div style="position:relative;width:720px;height:1000px;background:#f3f5f8">
<div class="serif" style="position:absolute;left:48px;top:56px;right:48px;color:#0a2240;font-size:42px;font-weight:500;line-height:1.12">What one keynote pays, in US dollars</div>
<svg width="720" height="1000" style="position:absolute;left:0;top:0"><defs><linearGradient id="fade2" x1="0" x2="1"><stop offset="0" stop-color="#d9581b"/><stop offset=".82" stop-color="#d9581b"/><stop offset="1" stop-color="#d9581b" stop-opacity="0"/></linearGradient></defs>{mbars}{mticks}</svg>
<div style="position:absolute;left:48px;right:48px;bottom:40px;color:#4a5f7a;font-size:19px;line-height:1.4">Source: National Speakers Bureau, keynote speaker cost guide, 2026. Planning ranges published by the bureau, not survey data.</div></div>''')
print('phone ok')
