"""Background art for the /blog header: the auditorium photo under a navy fade and grid, plus Ryan's cut-out.
Usage: python -I make_index_art.py <blog dir> <work dir>"""
import sys
from pathlib import Path
from PIL import Image
b, work = Path(sys.argv[1]), Path(sys.argv[2]); work.mkdir(parents=True, exist_ok=True)
photo = (b/'assets'/'where-to-find-speaking-opportunities'/'hero.webp').resolve().as_uri()
html = f'''<!doctype html><html><head><style>*{{margin:0}}html,body{{width:1600px;height:600px;overflow:hidden;background:#07182e}}
.p{{position:absolute;right:0;top:-120px;width:1500px}}
.t{{position:absolute;inset:0;background:linear-gradient(90deg,#07182e 0%,rgba(7,24,46,.92) 32%,rgba(7,24,46,.3) 62%,rgba(7,24,46,.05) 100%),linear-gradient(0deg,rgba(7,24,46,.6),rgba(7,24,46,0) 40%)}}
.g{{position:absolute;inset:0;background:linear-gradient(rgba(140,170,210,.07) 1px,transparent 1px) 0 0/48px 48px,linear-gradient(90deg,rgba(140,170,210,.07) 1px,transparent 1px) 0 0/48px 48px}}
</style></head><body><img class="p" src="{photo}"><div class="t"></div><div class="g"></div></body></html>'''
f = work/'index-bg.html'; f.write_text(html, encoding='utf8')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={'width':1600,'height':600}, device_scale_factor=1.5)
    pg.goto(f.resolve().as_uri()); pg.wait_for_load_state('networkidle'); pg.screenshot(path=str(work/'index-bg.png')); br.close()
Image.open(work/'index-bg.png').convert('RGB').save(b/'assets'/'_site'/'index-bg.webp', 'WEBP', quality=82)
r = Image.open(b/'tools'/'thumb-source'/'ryan-outlined.png').convert('RGBA')
r.thumbnail((900, 900)); r.save(b/'assets'/'_site'/'ryan.webp', 'WEBP', quality=88)
print('ok', r.size)
