"""Kontrola jakości kart.

  python3 lint.py            # wszystkie bloki
  python3 lint.py --test     # karty/_test.yaml
  python3 lint.py karty/A_struktury.yaml

Błędy (exit 1): struktura, duplikaty ID, LaTeX nie kompiluje się, zła luka, nieudana weryfikacja sympy.
Ostrzeżenia: za długie odpowiedzi, długie listy, podejrzane znaki.
"""
import collections
import json
import os
import re
import subprocess
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.cards import BLOKI, REPO, TOOLS, TYPY, load_all, load_file  # noqa: E402
from lib.markup import plain_words, split_math  # noqa: E402

ALLOWED = {'id', 'typ', 'pytanie', 'odpowiedz', 'tekst', 'dodatkowo', 'zrodlo', 'tagi', 'weryfikacja', 'kotwica'}
TEXT_FIELDS = ('pytanie', 'odpowiedz', 'tekst', 'dodatkowo', 'zrodlo')
CLOZE_RE = re.compile(r'\{\{c(\d+)::')
LIMITS = {'pytanie': 40, 'odpowiedz': 45, 'tekst': 60, 'dodatkowo': 60}

errors, warns = [], []


def err(c, msg):
    errors.append(f"[{c.get('_file')}] {c.get('id', '#%d' % c.get('_idx', -1))}: {msg}")


def warn(c, msg):
    warns.append(f"[{c.get('_file')}] {c.get('id', '#%d' % c.get('_idx', -1))}: {msg}")


def balanced_braces(t):
    t = re.sub(r'\\[{}]', '', t)
    d = 0
    for ch in t:
        d += (ch == '{') - (ch == '}')
        if d < 0:
            return False
    return d == 0


def check_text(c, field, s, math_jobs):
    if s.count('\\(') != s.count('\\)'):
        err(c, f'{field}: niesparowane \\( \\)')
    if s.count('\\[') != s.count('\\]'):
        err(c, f'{field}: niesparowane \\[ \\]')
    txt, segs = split_math(s)
    if '$' in txt:
        err(c, f'{field}: użyto $ — wzory tylko w \\( \\) lub \\[ \\]')
    if re.search(r'<(?![a-zA-Z/!])', txt):
        warn(c, f'{field}: znak < poza wzorem (HTML)')
    if field != 'tekst' and '{{' in s:
        err(c, f'{field}: "{{{{" poza polem tekst')
    for k, seg in enumerate(segs):
        disp = seg.startswith('\\[')
        inner = seg[2:-2]
        if not balanced_braces(CLOZE_RE.sub('', inner)):
            err(c, f'{field}: niezbalansowane nawiasy {{}} we wzorze: {seg[:60]}')
        math_jobs.append({'key': f"{c.get('id')}|{field}|{k}", 'tex': inner, 'display': disp})
    n = plain_words(s)
    lim = LIMITS.get(field)
    if lim and n > lim:
        warn(c, f'{field}: {n} słów (limit {lim})')
    items = len(re.findall(r'^\s*(?:-|\d+\.)\s+', s, re.M))
    if items > 4:
        warn(c, f'{field}: lista ma {items} pozycji (>4)')


def check_cloze(c, s):
    starts = list(CLOZE_RE.finditer(s))
    if not starts:
        err(c, 'tekst bez luki {{cN::...}}')
        return
    for m in starts:
        before = s[:m.start()]
        if before.count('\\(') != before.count('\\)') or before.count('\\[') != before.count('\\]'):
            err(c, 'luka zaczyna się WEWNĄTRZ wzoru — luka musi obejmować cały wzór')
        end = s.find('}}', m.end())
        if end < 0:
            err(c, 'niezamknięta luka')
            continue
        content = s[m.end():end].split('::')[0]
        if content.count('\\(') != content.count('\\)') or content.count('\\[') != content.count('\\]'):
            err(c, f'"}}}}" wewnątrz wzoru w luce c{m.group(1)} — rozdziel spacją: "}} }}"')
    nums = sorted({int(x) for x in CLOZE_RE.findall(s)})
    if nums != list(range(1, len(nums) + 1)):
        warn(c, f'numeracja luk nieciągła: {nums}')
    if len(nums) > 3:
        warn(c, f'{len(nums)} luk w jednej notatce (>3)')


def run_verify(c):
    code = c.get('weryfikacja')
    if not code:
        if c['typ'] == 'rachunek':
            warn(c, 'karta rachunkowa bez weryfikacji')
        return
    ns = {}
    try:
        exec('from sympy import *\nimport sympy\n' + code, ns)
    except Exception:
        err(c, 'weryfikacja nie przeszła:\n' + traceback.format_exc(limit=1))


def lint(groups, with_lessons=False):
    ids = collections.Counter()
    math_jobs = []
    stats = collections.Counter()
    for blok, cards in groups:
        if blok not in BLOKI:
            errors.append(f'nieznany blok {blok}')
        for c in cards:
            for k in c:
                if not k.startswith('_') and k not in ALLOWED:
                    err(c, f'nieznane pole {k}')
            cid = c.get('id', '')
            ids[cid] += 1
            if not re.match(rf'^{blok}\.[a-z0-9][a-z0-9._-]*$', cid):
                err(c, f'zły format ID (oczekiwane {blok}.xxx)')
            if c.get('typ') not in TYPY:
                err(c, f"zły typ {c.get('typ')}")
                continue
            stats[c['typ']] += 1
            if 'tekst' in c:
                if 'pytanie' in c or 'odpowiedz' in c:
                    err(c, 'luki (tekst) i pytanie/odpowiedz naraz')
                check_cloze(c, c['tekst'])
            elif not (c.get('pytanie') and c.get('odpowiedz')):
                err(c, 'brak pytanie/odpowiedz')
            if not c.get('zrodlo'):
                err(c, 'brak zrodlo')
            tags = c.get('tagi') or []
            if any(' ' in t for t in tags):
                err(c, 'tag ze spacją')
            if not any(t.startswith('kol::') for t in tags):
                err(c, 'brak tagu kol::')
            if not any(t.startswith(('wyklad::', 'lista::')) or t == 'zrodlo::uzupelnienie' for t in tags):
                err(c, 'brak tagu wyklad::/lista::/zrodlo::uzupelnienie')
            for f in TEXT_FIELDS:
                if c.get(f):
                    if not isinstance(c[f], str):
                        err(c, f'{f} nie jest tekstem')
                        continue
                    check_text(c, f, c[f], math_jobs)
            run_verify(c)
    for k, n in ids.items():
        if n > 1:
            errors.append(f'duplikat ID: {k} ×{n}')
    n_lessons = 0
    if with_lessons:
        from lint_lessons import lint_lessons
        per_blok_ids, n_lessons = lint_lessons(errors, warns, math_jobs)
        for blok, cards in groups:
            for c in cards:
                k = c.get('kotwica')
                if k and k not in per_blok_ids.get(blok, set()):
                    err(c, f'kotwica {k} nie istnieje w lekcji bloku {blok}')
    if math_jobs:
        r = subprocess.run(['node', os.path.join(TOOLS, 'texcheck.cjs')], input=json.dumps(math_jobs),
                           capture_output=True, text=True, cwd=REPO)
        if r.returncode != 0:
            errors.append('texcheck padł: ' + r.stderr[-500:])
        else:
            for e in json.loads(r.stdout):
                errors.append(f"LaTeX ({e['engine']}) {e['key']}: {e['msg']}  <<{e['tex'][:80]}>>")
    return stats, len(math_jobs), n_lessons


def main():
    args = sys.argv[1:]
    with_lessons = False
    if args == ['--test']:
        groups = [load_file(os.path.join(TOOLS, 'test', '_test.yaml'))]
    elif args:
        groups = [load_file(p) for p in args]
    else:
        groups = load_all()
        with_lessons = True
    stats, nmath, nles = lint(groups, with_lessons)
    total = sum(stats.values())
    print(f'Karty: {total} | ' + ', '.join(f'{k}: {v}' for k, v in sorted(stats.items()))
          + f' | lekcje: {nles} | wzorów: {nmath}')
    for w in warns:
        print('OSTRZEŻENIE', w)
    for e in errors:
        print('BŁĄD', e)
    print(f'{len(errors)} błędów, {len(warns)} ostrzeżeń')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
