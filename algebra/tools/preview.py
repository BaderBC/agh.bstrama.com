"""Podgląd kart tak, jak w Anki (ten sam HTML/CSS, MathJax 3), w trybie jasnym i ciemnym, szerokość telefonu.

  python3 preview.py --test                 # karty testowe
  python3 preview.py karty/A_struktury.yaml  # wybrany plik
  python3 preview.py --ids A.grupa.def,A.ciało.def

Wynik: out/preview/index.html + zrzuty out/preview/NNN_<id>.png (każda strona karty osobno)
oraz lista błędów MathJax wykrytych w przeglądarce.
"""
import argparse
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.cards import ALG, BLOKI, CSS, REPO, TOOLS, TYPY, load_all, load_file  # noqa: E402
from lib.markup import to_html  # noqa: E402

CLOZE_RE = re.compile(r'\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}', re.S)


def cloze(text, n, back):
    def r(m):
        num, content, hint = int(m.group(1)), m.group(2), m.group(3)
        if num != n:
            return content
        if back:
            return f'<span class="cloze">{content}</span>'
        return f'<span class="cloze">[{hint or "..."}]</span>'
    return CLOZE_RE.sub(r, text)


def faces(c):
    blok = BLOKI[c['_blok']]
    meta = f'<div class="meta"><span class="chip {c["typ"]}">{TYPY[c["typ"]]}</span><span>{blok}</span></div>'
    tail = ''
    if c.get('dodatkowo'):
        tail += f'<div class="extra"><span class="lbl">Dodatkowo</span>{to_html(c["dodatkowo"])}</div>'
    from lib.cards import link
    lk = link(c)
    tail += f'<div class="src">{to_html(c.get("zrodlo"))}' + (f' · <a href="{lk}">lekcja</a>' if lk else '') + '</div>'
    out = []
    if 'tekst' in c:
        t = to_html(c['tekst'])
        for n in sorted({int(x) for x in re.findall(r'\{\{c(\d+)::', c['tekst'])}):
            out.append((f'c{n}', f'<div class="wrap">{meta}<div class="q">{cloze(t, n, False)}</div></div>',
                        f'<div class="wrap">{meta}<div class="q">{cloze(t, n, True)}</div>{tail}</div>'))
    else:
        q = f'{meta}<div class="q">{to_html(c["pytanie"])}</div>'
        out.append(('', f'<div class="wrap">{q}</div>',
                    f'<div class="wrap">{q}<hr id="answer"><div class="a">{to_html(c["odpowiedz"])}</div>{tail}</div>'))
    return out


PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8">
<style>{css}
body {{ margin:0; background:#ccc; font-family: sans-serif; }}
.row {{ display:flex; gap:10px; padding:10px; background:#ccc; }}
.side {{ width:390px; border-radius:10px; overflow:hidden; }}
.lab {{ font: 11px monospace; color:#333; padding:4px 10px 0; background:#ccc; }}
.sep {{ height:4px; background:#888; }}
</style>
<script>
window.MathJax = {{ tex: {{ inlineMath: [['\\\\(','\\\\)']], displayMath: [['\\\\[','\\\\]']],
  processEscapes: false, processEnvironments: false }}, startup: {{ typeset: true }} }};
</script>
<script src="{mj}"></script></head><body>{body}</body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='*')
    ap.add_argument('--test', action='store_true')
    ap.add_argument('--ids')
    ap.add_argument('--no-shots', action='store_true')
    a = ap.parse_args()
    if a.test:
        groups = [load_file(os.path.join(TOOLS, 'test', '_test.yaml'))]
    elif a.files:
        groups = [load_file(p) for p in a.files]
    else:
        groups = load_all()
    cards = [c for _, cs in groups for c in cs]
    if a.ids:
        want = set(a.ids.split(','))
        cards = [c for c in cards if c['id'] in want]

    outdir = os.path.join(ALG, 'out', 'preview')
    os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir):
        if f.endswith('.png'):
            os.remove(os.path.join(outdir, f))
    rows = []
    for c in cards:
        for suffix, front, back in faces(c):
            key = c['id'] + (('.' + suffix) if suffix else '')
            rid = f'r{len(rows):03d}'
            rows.append((rid, key))
            col = lambda night: (f'<div class="side"><div class="card{" nightMode" if night else ""}">{front}</div>'
                                 f'<div class="sep"></div><div class="card{" nightMode" if night else ""}">{back}</div></div>')
            rows[-1] = (rid, key, f'<div class="lab">{html.escape(key)}</div><div class="row" id="{rid}">{col(False)}{col(True)}</div>')
    body = ''.join(r[2] for r in rows)
    mj = 'file://' + os.path.join(REPO, 'node_modules', 'mathjax-full', 'es5', 'tex-chtml-full.js')
    page = os.path.join(outdir, 'index.html')
    with open(page, 'w', encoding='utf-8') as f:
        f.write(PAGE.format(css=CSS, mj=mj, body=body))
    print(f'{page}: {len(rows)} stron kart')
    if a.no_shots:
        return

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 820, 'height': 900}, device_scale_factor=1)
        pg.goto('file://' + page)
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        pg.wait_for_timeout(300)
        bad = pg.evaluate("""() => Array.from(document.querySelectorAll('mjx-merror')).map(e => {
            const row = e.closest('.row'); return (row ? row.id : '?') + ': ' + (e.getAttribute('data-mjx-error') || e.textContent); })""")
        wide = pg.evaluate("""() => Array.from(document.querySelectorAll('.card:not(.nightMode) mjx-container')).filter(m => {
            const w = m.closest('.wrap'); if (!w) return false;
            const cs = getComputedStyle(w), right = w.getBoundingClientRect().right - parseFloat(cs.paddingRight);
            return m.scrollWidth > m.clientWidth + 1 || m.getBoundingClientRect().right > right + 1;
          }).map(m => m.closest('.row').id)""")
        unrendered = pg.evaluate(r"""() => Array.from(document.querySelectorAll('.row')).filter(r => /\\\(|\\\[/.test(r.innerText)).map(r => r.id)""")
        for i, (rid, key, _) in enumerate(rows):
            pg.locator('#' + rid).screenshot(path=os.path.join(outdir, f'{i:03d}_{key}.png'))
        b.close()
    idmap = {r[0]: r[1] for r in rows}
    for e in bad:
        rid = e.split(':')[0]
        print('BŁĄD MathJax', idmap.get(rid, rid), e)
    for rid in unrendered:
        print('NIEWYRENDEROWANY wzór w', idmap.get(rid, rid))
    for rid in sorted(set(wide)):
        print('ZA SZEROKI wzór (telefon 390px) w', idmap.get(rid, rid))
    print(f'zrzuty: {outdir} | błędów MathJax: {len(bad)} | niewyrenderowanych: {len(unrendered)} '
          f'| za szerokich: {len(set(wide))}')
    if bad or unrendered or wide:
        sys.exit(1)


if __name__ == '__main__':
    main()
