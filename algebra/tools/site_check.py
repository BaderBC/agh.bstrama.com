"""Kontrola zbudowanych stron algebry (najpierw: ALGEBRA_SZKICE=1 pnpm build).

  python3 algebra/tools/site_check.py            # wszystkie strony /algebra*
  python3 algebra/tools/site_check.py --open     # dodatkowo zrzuty z rozwiniętymi rozwiązaniami i fiszkami

Sprawdza (telefon 390px): poziome przewinięcie strony, wzory szersze niż kontener, błędy KaTeX,
resztki składni (:::, $$, \\(), „undefined”. Zrzuty: algebra/out/site/<strona>-<telefon|desktop>.png
"""
import functools
import glob
import http.server
import os
import sys
import threading

from playwright.sync_api import sync_playwright

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(TOOLS))
DIST = os.path.join(REPO, 'dist')
OUT = os.path.join(REPO, 'algebra', 'out', 'site')

CHECK_JS = r"""() => {
  const issues = [];
  if (document.documentElement.scrollWidth > window.innerWidth + 1)
    issues.push('strona przewija się w poziomie (' + document.documentElement.scrollWidth + 'px)');
  for (const e of document.querySelectorAll('.katex-error')) issues.push('błąd KaTeX: ' + (e.title || e.textContent).slice(0, 120));
  for (const m of document.querySelectorAll('.katex-display, .alg-body .katex, .fc .katex')) {
    const box = m.closest('.blk, .fc, .alg-body, .alg-tldr');
    const wide = m.scrollWidth > m.clientWidth + 1 ||
      (box && m.getBoundingClientRect().right > box.getBoundingClientRect().right + 1);
    if (wide) {
      const near = m.closest('[id]');
      issues.push('za szeroki wzór' + (near ? ' w #' + near.id : '') + ': ' + m.textContent.slice(0, 60));
    }
  }
  const txt = document.body.innerText;
  for (const bad of [':::', '$$', '\\(', '\\[', 'undefined', 'NaN', '{{c'])
    if (txt.includes(bad)) issues.push('resztka składni: ' + bad);
  return issues;
}"""


def main():
    open_all = '--open' in sys.argv
    pages = sorted(glob.glob(os.path.join(DIST, 'algebra.html')) + glob.glob(os.path.join(DIST, 'algebra', '*.html')))
    if not pages:
        sys.exit('Brak dist/algebra* — uruchom najpierw: ALGEBRA_SZKICE=1 pnpm build')
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, '*.png')):
        os.remove(f)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=DIST)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_address[1]}'
    total = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for vw, label in ((390, 'telefon'), (1100, 'desktop')):
            pg = b.new_page(viewport={'width': vw, 'height': 860}, device_scale_factor=1)
            for path in pages:
                rel = os.path.relpath(path, DIST)
                name = rel.replace('/', '_').removesuffix('.html')
                pg.goto(f'{base}/{rel}')
                pg.wait_for_load_state('networkidle')
                if open_all:
                    pg.evaluate("() => document.querySelectorAll('details').forEach(d => d.open = true)")
                issues = pg.evaluate(CHECK_JS) if label == 'telefon' else []
                for i in issues:
                    print(f'BŁĄD {rel} [{label}]: {i}')
                total += len(issues)
                pg.screenshot(path=os.path.join(OUT, f'{name}-{label}.png'), full_page=True)
            pg.close()
        b.close()
    srv.shutdown()
    print(f'{len(pages)} stron, {total} problemów, zrzuty: {os.path.relpath(OUT, REPO)}')
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
