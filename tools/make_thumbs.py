"""Make a YouTube-style thumbnail for every blog post: Ryan's cut-out, big words, and a prop for the topic.

Usage: python -I make_thumbs.py <blog dir> <work dir> [slug ...]
Writes <blog dir>/assets/<slug>/thumb.webp (1600x900). Needs Playwright and Pillow.
"""
import sys, json, html as H
from pathlib import Path

BLOG = Path(sys.argv[1]); WORK = Path(sys.argv[2]); ONLY = set(sys.argv[3:])
SRC = BLOG / 'tools' / 'thumb-source'
WORK.mkdir(parents=True, exist_ok=True)
PAINT = (SRC / 'paint.svg').read_text(encoding='utf8')
LOGO = (SRC / 'logo.svg').read_text(encoding='utf8')
RYAN = (SRC / 'ryan-outlined.png').resolve().as_uri()
HEADSHOT = (SRC / 'ryan-headshot.jpg').resolve().as_uri()

YELLOW, FLAME, WHITE, INK = '#ffc83d', '#f5793b', '#ffffff', '#07182e'

def photo(slug):
    return (BLOG / 'assets' / slug / 'hero.webp').resolve().as_uri()

# Ryan placements: (left, top, width)
RYAN_POS = {
    'right-big': (567, 9, 830), 'left-big': (-110, 9, 830),
    'right-mid': (720, 110, 660), 'left-mid': (-90, 110, 660),
}
# where the words go for each placement: (left, width)
COPY_POS = {'right-big': (62, 650), 'left-big': (700, 510), 'right-mid': (62, 520), 'left-mid': (720, 490)}

def prop_photo(slug, fx, fy, tx, ty, w=1400, mask='46% 52%', blend='normal'):
    """A stage photo, moved so its object (fx, fy as fractions) lands at (tx, ty), faded at the edges."""
    h = w * 1131 / 2000
    left, top = tx - fx * w, ty - fy * h
    return (f'<img class="prop" src="{photo(slug)}" alt="" style="left:{left:.0f}px;top:{top:.0f}px;width:{w}px;'
            f'mix-blend-mode:{blend};-webkit-mask-image:radial-gradient(ellipse {mask} at {fx*100:.0f}% {fy*100:.0f}%,#000 35%,transparent 100%);'
            f'mask-image:radial-gradient(ellipse {mask} at {fx*100:.0f}% {fy*100:.0f}%,#000 35%,transparent 100%)">')

ONE_SHEET = f'''<div class="sheet" style="left:540px;top:140px">
<div class="sheet__bar"></div><img src="{HEADSHOT}" alt=""><b>YOUR NAME</b><i>Keynote speaker on ...</i>
<s style="width:88%"></s><s style="width:94%"></s><s style="width:70%"></s>
<em>TALKS</em><s style="width:80%"></s><s style="width:66%"></s><em>PAST STAGES</em><s style="width:90%"></s><s style="width:52%"></s></div>'''

SCRIPT_CARD = '''<div class="card" style="left:505px;top:120px">
<p>&ldquo;Please welcome</p><p>someone who has</p><p>spent ten years&hellip;&rdquo;</p><u></u><u></u><u style="width:60%"></u></div>'''

PLAYER = '''<div class="player"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12-7.5z" fill="#fff"/></svg>
<div class="player__track"><div class="player__done"></div><div class="player__knob"></div></div><span>0:30 / 2:00</span></div>
<div class="bigplay"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="#07182e"/></svg></div>'''

# bg: a CSS background for the frame; ink: colour of the plain words
POSTS = {
 'how-to-get-speaking-engagements': dict(
     bg='#0a1a33', ryan='right-mid', brush=YELLOW, arrow=(560, 470),
     prop=prop_photo('how-to-get-speaking-engagements', .75, .58, 640, 430),
     lines=[('big', 'NO NAME YET?', 74), ('paint', 'GET BOOKED', 118), ('sub', 'How to get speaking engagements', 28)]),
 'where-to-find-speaking-opportunities': dict(
     bg='#07182e', ryan='left-big', brush=FLAME,
     prop=prop_photo('where-to-find-speaking-opportunities', .78, .5, 1010, 360, w=1500, mask='60% 70%'),
     lines=[('big', 'WHERE THE', 88), ('paint', 'PAID STAGES', 118), ('big', 'ARE HIDING', 88)]),
 'how-to-get-paid-to-speak': dict(
     bg='radial-gradient(ellipse 55% 75% at 74% 40%,#ff6a3d 0%,#ef4136 45%,#b81f16 100%)', ryan='right-big', brush=YELLOW,
     prop=prop_photo('how-to-get-paid-to-speak', .84, .55, 690, 600, w=1000, blend='screen'),
     lines=[('strike', 'UNPAID TALKS', 84), ('paint', 'PAID TALKS', 126), ('sub', 'A step by step plan', 30)]),
 'speakers-bureau-vs-speaking-agent': dict(
     bg='#05070c', ryan='right-mid', brush=WHITE,
     prop=prop_photo('speakers-bureau-vs-speaking-agent', .74, .62, 660, 430, w=1300),
     lines=[('big', 'BUREAU', 110), ('sticker', 'VS', 60), ('paint', 'AGENT?', 124), ('sub', 'Who actually gets you booked', 28)]),
 'how-much-do-speakers-get-paid': dict(
     bg='#ffc83d', ink=INK, ryan='left-big', brush=INK, brushtext=YELLOW, grid='rgba(7,24,46,.08)',
     lines=[('sub', 'What a keynote pays', 34), ('big', '$1,500', 150), ('sticker', 'TO', 44), ('paint', '$100K+', 150)]),
 'what-is-a-keynote-speaker': dict(
     bg='#05070c', ryan='right-mid', brush=WHITE, arrow=(540, 500),
     prop=prop_photo('what-is-a-keynote-speaker', .73, .5, 640, 330, w=1500),
     lines=[('big', 'WHAT IS A', 80), ('paint', 'KEYNOTE', 126), ('big', 'SPEAKER?', 80)]),
 'how-to-become-a-motivational-speaker': dict(
     bg='radial-gradient(ellipse 60% 80% at 28% 40%,#ff9a4d 0%,#f5793b 45%,#c4481a 100%)', ryan='left-big', brush=INK, brushtext=WHITE,
     lines=[('big', 'BECOME A', 84), ('paint', 'MOTIVATIONAL', 104), ('big', 'SPEAKER', 84), ('sub', 'Without being famous first', 30)]),
 'call-for-speakers': dict(
     bg='#0a1a33', ryan='right-mid', brush=YELLOW,
     prop=prop_photo('call-for-speakers', .71, .5, 650, 380, w=1300),
     lines=[('big', 'CALL FOR', 92), ('paint', 'SPEAKERS', 120), ('sticker', 'GET PICKED', 40)]),
 'speaker-one-sheet': dict(
     bg='#f3f5f8', ink=INK, ryan='right-big', brush=FLAME, grid='rgba(7,24,46,.07)', copyw=430,
     prop=ONE_SHEET,
     lines=[('big', 'THE', 96), ('paint', 'ONE SHEET', 96), ('sub', 'What to put on it', 30)]),
 'speaker-demo-reel': dict(
     bg='#0a1a33', ryan='left-mid', brush=WHITE,
     prop=prop_photo('speaker-demo-reel', .5, .5, 640, 360, w=1280, mask='80% 80%') + PLAYER,
     lines=[('big', 'YOUR REEL:', 80), ('paint', 'FIRST 30s', 124), ('sub', 'What organizers watch first', 28)]),
 'how-to-hire-a-keynote-speaker': dict(
     bg='#0a1a33', ryan='left-mid', brush=WHITE,
     prop=prop_photo('how-to-hire-a-keynote-speaker', .73, .66, 610, 470, w=1300),
     lines=[('sticker', 'FOR ORGANIZERS', 34), ('big', 'HIRING A', 88), ('paint', 'KEYNOTE?', 120)]),
 'how-to-introduce-a-guest-speaker': dict(
     bg='#05070c', ryan='right-mid', brush=YELLOW, copyw=430,
     prop=SCRIPT_CARD,
     lines=[('big', 'INTRODUCE', 84), ('big', 'A SPEAKER', 84), ('paint', 'COPY THIS', 104), ('sub', 'Word for word templates', 28)]),
}

CSS = '''
*{margin:0;box-sizing:border-box}
html,body{width:1280px;height:720px;overflow:hidden}
.f{position:relative;width:1280px;height:720px;overflow:hidden;font-family:'Schibsted Grotesk',sans-serif;color:var(--ink)}
.prop{position:absolute;max-width:none}
.grid{position:absolute;inset:0;background:linear-gradient(var(--grid) 2px,transparent 2px) 0 0/64px 64px,linear-gradient(90deg,var(--grid) 2px,transparent 2px) 0 0/64px 64px}
.shade{position:absolute;inset:0}
.ryan{position:absolute;height:auto;filter:drop-shadow(0 18px 30px rgba(0,0,0,.5))}
.logo{position:absolute;top:40px;display:flex;align-items:center;gap:10px;padding:9px 16px 9px 12px;border-radius:999px;background:#07182e;color:#fff;box-shadow:0 6px 18px rgba(0,0,0,.3)}
.logo svg{height:30px;width:auto}.logo span{font-weight:700;font-size:19px;letter-spacing:-.02em}
.copy{position:absolute;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding-top:44px}
.big,.strike,.sub{width:max-content;white-space:nowrap}
.big,.strike{font-weight:900;line-height:.95;letter-spacing:-.02em;text-shadow:var(--shadow)}
.strike{position:relative;opacity:.85}
.strike:after{content:"";position:absolute;left:-10px;right:-10px;top:44%;height:14px;background:var(--brush);transform:rotate(-4deg);border-radius:4px;box-shadow:0 4px 10px rgba(0,0,0,.35)}
.paint{position:relative;width:max-content;margin:16px 0 10px 18px;transform:rotate(-2deg);transform-origin:left center}
.paint svg{position:absolute;left:-26px;top:-10px;width:calc(100% + 52px);height:calc(100% + 26px);filter:drop-shadow(0 8px 14px rgba(0,0,0,.3))}
.paint svg g{fill:var(--brush)}
.paint span{position:relative;display:block;padding:4px 4px 8px;font-weight:900;line-height:.88;letter-spacing:-.03em;white-space:nowrap;color:var(--brushtext)}
.sticker{width:max-content;margin:12px 0;padding:8px 18px 10px;background:var(--sticker);color:#07182e;font-weight:900;letter-spacing:.01em;line-height:1;transform:rotate(-3deg);box-shadow:0 8px 18px rgba(0,0,0,.3)}
.sub{margin-top:16px;font-weight:700;letter-spacing:-.01em;text-shadow:var(--shadow-soft)}
.arrow{position:absolute;width:150px;filter:drop-shadow(0 4px 8px rgba(0,0,0,.35))}
.sheet{position:absolute;width:300px;padding:0 26px 26px;background:#fff;transform:rotate(6deg);box-shadow:0 30px 60px -20px rgba(7,24,46,.55),0 4px 12px rgba(7,24,46,.15);display:flex;flex-direction:column;gap:9px}
.sheet__bar{height:14px;margin:0 -26px 14px;background:#f5793b}
.sheet img{width:110px;height:110px;object-fit:cover;border-radius:3px;margin-bottom:6px}
.sheet b{font-weight:900;font-size:30px;color:#07182e;letter-spacing:-.02em;line-height:1}
.sheet i{font-style:normal;font-weight:700;font-size:15px;color:#b5410f}
.sheet s{display:block;height:9px;border-radius:5px;background:#d3d9e2}
.sheet em{font-style:normal;font-weight:900;font-size:13px;letter-spacing:.08em;color:#07182e;margin-top:8px}
.card{position:absolute;width:300px;padding:28px 30px 30px;background:#fbf6ea;transform:rotate(-5deg);box-shadow:0 30px 60px -20px rgba(0,0,0,.8);font-family:'Besley',serif;font-style:italic;color:#0a2240}
.card p{font-size:27px;line-height:1.25}
.card u{display:block;height:2px;margin-top:22px;background:rgba(10,34,64,.25);text-decoration:none}
.player{position:absolute;left:0;right:0;bottom:0;height:64px;display:flex;align-items:center;gap:18px;padding:0 28px;background:linear-gradient(0deg,rgba(0,0,0,.7),rgba(0,0,0,0));color:#fff;font-weight:700;font-size:20px}
.player svg{width:30px;height:30px}
.player__track{position:relative;flex:1;height:7px;background:rgba(255,255,255,.35);border-radius:4px}
.player__done{position:absolute;left:0;top:0;bottom:0;width:25%;background:#f5793b;border-radius:4px}
.player__knob{position:absolute;left:25%;top:50%;width:20px;height:20px;margin:-10px 0 0 -10px;background:#fff;border-radius:50%}
.bigplay{position:absolute;left:575px;top:240px;width:110px;height:110px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;box-shadow:0 12px 30px rgba(0,0,0,.45)}
.bigplay svg{width:54px;height:54px;margin-left:8px}
'''

def page(slug, d):
    light = d.get('ink') == INK
    rl, rt, rw = RYAN_POS[d['ryan']]
    cl, cw = COPY_POS[d['ryan']]
    cw = d.get('copyw', cw)
    right = d['ryan'].startswith('right')
    tone = '243,245,248' if d['bg'] == '#f3f5f8' else ('255,200,61' if d['bg'] == '#ffc83d' else None)
    if tone is None:
        shade = (f'linear-gradient({"90deg" if right else "270deg"}, rgba(5,10,20,.78) 0%, rgba(5,10,20,.45) 35%, rgba(5,10,20,0) 60%),'
                 'linear-gradient(0deg, rgba(0,0,0,.35) 0%, rgba(0,0,0,0) 30%)')
        if d['bg'].startswith('radial'):
            shade = 'linear-gradient(0deg, rgba(0,0,0,.25) 0%, rgba(0,0,0,0) 30%)'
    else:
        shade = 'none'
    sticker = YELLOW if d['brush'] not in (YELLOW,) else FLAME
    if slug == 'how-much-do-speakers-get-paid':
        sticker = WHITE
    style = (f"background:{d['bg']};--ink:{d.get('ink', WHITE)};--brush:{d['brush']};--brushtext:{d.get('brushtext', INK)};"
             f"--sticker:{sticker};--grid:{d.get('grid', 'rgba(255,255,255,.06)')};"
             f"--shadow:{'none' if light else '0 5px 0 rgba(0,0,0,.28),0 12px 28px rgba(0,0,0,.35)'};"
             f"--shadow-soft:{'none' if light else '0 3px 10px rgba(0,0,0,.45)'}")
    parts = []
    for kind, text, size in d['lines']:
        t = H.escape(text)
        if kind == 'paint':
            parts.append(f'<div class="paint fit">{PAINT}<span style="font-size:{size}px">{t}</span></div>')
        elif kind == 'sticker':
            parts.append(f'<div class="sticker" style="font-size:{size}px">{t}</div>')
        else:
            parts.append(f'<div class="{kind} fit" style="font-size:{size}px">{t}</div>')
    arrow = ''
    if d.get('arrow'):
        ax, ay = d['arrow']
        arrow = (f'<svg class="arrow" style="left:{ax}px;top:{ay}px" viewBox="0 0 260 150" fill="none" aria-hidden="true"><g stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">'
                 '<path d="M12 22 C 70 128, 160 138, 236 96"/><path d="M196 74 L 238 95 L 204 130"/></g></svg>')
    logo_pos = 'left:56px' if right else 'right:56px'
    ryan_shadow = 'filter:drop-shadow(0 18px 34px rgba(7,24,46,.45))' if light else ''
    body = f'''<div class="f" style="{style}">
{d.get('prop', '')}
<div class="grid"></div><div class="shade" style="background:{shade}"></div>
<img class="ryan" style="left:{rl}px;top:{rt}px;width:{rw}px;{ryan_shadow}" src="{RYAN}" alt="">
<div class="logo" style="{logo_pos}">{LOGO}<span>Scaled Leverage</span></div>
<div class="copy" style="left:{cl}px;width:{cw}px">{''.join(parts)}</div>{arrow}
</div>'''
    fit = '''<script>
document.fonts.ready.then(()=>{const max=document.querySelector('.copy').clientWidth;
document.querySelectorAll('.fit').forEach(el=>{const s=el.querySelector('span')||el;let fs=parseFloat(getComputedStyle(s).fontSize);
while(el.getBoundingClientRect().width>max&&fs>30){fs-=2;s.style.fontSize=fs+'px'}});document.body.dataset.ready='1'});
</script>'''
    return ('<!doctype html><html><head><meta charset="utf-8">'
            '<link href="https://fonts.googleapis.com/css2?family=Besley:ital,wght@1,500&family=Schibsted+Grotesk:wght@700;900&display=block" rel="stylesheet">'
            f'<style>{CSS}</style></head><body>{body}{fit}</body></html>')

def main():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    todo = [s for s in POSTS if not ONLY or s in ONLY]
    with sync_playwright() as p:
        b = p.chromium.launch()
        for slug in todo:
            f = WORK / f'{slug}.html'
            f.write_text(page(slug, POSTS[slug]), encoding='utf8')
            pg = b.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1.25)
            pg.goto(f.resolve().as_uri()); pg.wait_for_load_state('networkidle')
            pg.wait_for_function('document.body.dataset.ready==="1"'); pg.wait_for_timeout(300)
            png = WORK / f'{slug}.png'
            pg.screenshot(path=str(png)); pg.close()
            Image.open(png).convert('RGB').save(BLOG / 'assets' / slug / 'thumb.webp', 'WEBP', quality=86)
            print('ok', slug)
        b.close()
    words = {s: ' '.join(t for k, t, _ in POSTS[s]['lines'] if k != 'sub') for s in POSTS}
    (WORK / 'words.json').write_text(json.dumps(words, indent=1), encoding='utf8')

main()
