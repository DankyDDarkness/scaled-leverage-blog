"""Turn blog/posts/*.md into blog/dist/ (index.json + posts/<slug>.json + assets/).

Run:  python -I build_blog.py <blog folder>
The site fetches dist/ from wherever it is hosted (BLOG_SOURCE). No packages needed.
"""
import html, json, re, shutil, sys
from pathlib import Path

root = Path(sys.argv[1]); out = Path(sys.argv[2]) if len(sys.argv) > 2 else root / 'dist'

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    def link(m):
        text, url = m.group(1), m.group(2)
        ext = url.startswith('http')
        attrs = ' rel="noopener" target="_blank"' if ext else ''
        return f'<a href="{html.escape(url)}"{attrs}>{text}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, t)

def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]

def convert(md):
    lines = md.split('\n'); i = 0; outp = []; heads = []; faqs = []; cur_h2 = ''
    while i < len(lines):
        ln = lines[i]
        if not ln.strip(): i += 1; continue
        if ln.lstrip().startswith('<'):
            outp.append(ln); i += 1; continue
        m = re.match(r'(#{2,3}) (.*)', ln)
        if m:
            lvl, txt = len(m.group(1)), m.group(2).strip(); hid = slugify(txt)
            if lvl == 2: heads.append({'id': hid, 'text': txt}); cur_h2 = txt
            outp.append(f'<h{lvl} id="{hid}">{inline(txt)}</h{lvl}>')
            if lvl == 3 and cur_h2.lower().startswith('questions'):
                ans = []; j = i + 1
                while j < len(lines) and lines[j].strip() and not lines[j].startswith('#'): ans.append(lines[j]); j += 1
                faqs.append({'q': txt, 'a': ' '.join(ans).strip()})
            i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'): rows.append(lines[i]); i += 1
            cells = [[c.strip() for c in r.strip('|').split('|')] for r in rows if not re.match(r'^\|[\s|:-]+\|$', r)]
            head, body = cells[0], cells[1:]
            t = ['<div class="sl-post__table"><table><thead><tr>' + ''.join(f'<th scope="col">{inline(c)}</th>' for c in head) + '</tr></thead><tbody>']
            for r in body:
                t.append('<tr>' + ''.join((f'<th scope="row">{inline(c)}</th>' if k == 0 else f'<td data-label="{html.escape(head[k])}">{inline(c)}</td>') for k, c in enumerate(r)) + '</tr>')
            t.append('</tbody></table></div>'); outp.append(''.join(t)); continue
        if ln.startswith('>'):
            block = []
            while i < len(lines) and lines[i].startswith('>'): block.append(lines[i][1:].strip()); i += 1
            paras = ' '.join(x if x else '\n' for x in block).split('\n')
            outp.append('<blockquote>' + ''.join(f'<p>{inline(x.strip())}</p>' for x in paras if x.strip()) + '</blockquote>'); continue
        if re.match(r'(- |\d+\. )', ln):
            tag = 'ol' if ln[0].isdigit() else 'ul'; items = []
            while i < len(lines) and re.match(r'(- |\d+\. )', lines[i]):
                items.append(re.sub(r'^(- |\d+\. )', '', lines[i])); i += 1
            outp.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>'); continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r'(#{2,3} |- |\d+\. |\||<|>)', lines[i]): para.append(lines[i].strip()); i += 1
        outp.append(f'<p>{inline(" ".join(para))}</p>')
    return '\n'.join(outp), heads, faqs

def parse(p):
    s = p.read_text(encoding='utf8'); _, fm, body = s.split('---', 2)
    meta = {}
    for ln in fm.strip().split('\n'):
        k, v = ln.split(':', 1); meta[k.strip()] = v.strip()
    h, heads, faqs = convert(body.strip())
    words = len(re.findall(r"[A-Za-z']+", re.sub(r'<[^>]+>', ' ', h)))
    meta.update(html=h, headings=heads, faqs=faqs, words=words)
    return meta

out.mkdir(exist_ok=True)
for child in out.iterdir():
    shutil.rmtree(child) if child.is_dir() else child.unlink()
(out / 'posts').mkdir()
posts = [parse(p) for p in sorted((root / 'posts').glob('*.md'))]
posts.sort(key=lambda m: int(m.get('order') or 999))
posts.sort(key=lambda m: m['date_published'], reverse=True)
for m in posts: (out / 'posts' / f"{m['slug']}.json").write_text(json.dumps(m, ensure_ascii=False), encoding='utf8')
keys = ['slug', 'title', 'meta_description', 'author', 'date_published', 'date_updated', 'reading_minutes', 'hero_image', 'hero_alt', 'cta']
(out / 'index.json').write_text(json.dumps([{k: m.get(k, '') for k in keys} for m in posts], ensure_ascii=False, indent=1), encoding='utf8')
if (root / 'assets').exists(): shutil.copytree(root / 'assets', out / 'assets')
(out / '.nojekyll').write_text('', encoding='utf8')  # GitHub Pages: serve folders like _site as they are
print(len(posts), 'posts ->', out)
