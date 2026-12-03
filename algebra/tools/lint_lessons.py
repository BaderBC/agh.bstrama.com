"""Kontrola lekcji algebra/lekcje/*.md (wywoływana z lint.py).

- frontmatter: blok, minuty, tldr (2–6), nazwa pliku = slug z bloki.json
- wzory $…$ / $$…$$: sparowane i kompilują się w KaTeX (strict)
- bloki :::nazwa — znane nazwy, poprawne zagnieżdżenie (zadanie: 4 dwukropki, w środku wskazowka/wynik/rozwiazanie)
- id bloków: format <blok>-…, unikalne; przyklad i zadanie muszą mieć id
- weryfikacja: dla każdego przykładu/zadania funkcja check_<id> w algebra/weryfikacja/<blok>.py
  (chyba że blok ma atrybut weryfikacja=brak); wszystkie check_* muszą przejść
"""
import glob
import importlib.util
import os
import re
import traceback

import yaml

from lib.cards import ALG, SLUG

BLOCKS = {'def', 'tw', 'intuicja', 'uwaga', 'pulapka', 'metoda', 'przyklad', 'zadanie'}
REVEALS = {'wskazowka', 'wynik', 'rozwiazanie'}
FENCE = re.compile(r'^(:{3,})\s*([a-z]*)(.*)$')
MATH = re.compile(r'(?<!\\)\$\$(.+?)(?<!\\)\$\$|(?<!\\)\$(?!\$)(.+?)(?<!\\)\$', re.S)


def parse_attrs(rest):
    m = re.search(r'\{([^}]*)\}\s*$', rest)
    attrs = {}
    if not m:
        return attrs
    for tok in re.findall(r'#[\w-]+|[\w-]+="[^"]*"|[\w-]+=[^\s"]+', m.group(1)):
        if tok.startswith('#'):
            attrs['id'] = tok[1:]
        else:
            k, v = tok.split('=', 1)
            attrs[k] = v.strip('"')
    return attrs


def lint_lessons(errors, warns, math_jobs):
    files = sorted(glob.glob(os.path.join(ALG, 'lekcje', '*.md')))
    all_ids = {}
    per_blok_ids = {}
    for path in files:
        fn = os.path.basename(path)
        E = lambda m, ln=None: errors.append(f'[{fn}{":" + str(ln) if ln else ""}] {m}')  # noqa: E731
        W = lambda m, ln=None: warns.append(f'[{fn}{":" + str(ln) if ln else ""}] {m}')  # noqa: E731
        text = open(path, encoding='utf-8').read()
        m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
        if not m:
            E('brak frontmattera')
            continue
        fm = yaml.safe_load(m.group(1))
        blok = str(fm.get('blok'))
        if blok not in SLUG:
            E(f'nieznany blok {blok}')
            continue
        if fn != SLUG[blok] + '.md':
            E(f'nazwa pliku powinna być {SLUG[blok]}.md')
        if not isinstance(fm.get('minuty'), int):
            E('minuty: liczba całkowita')
        tldr = fm.get('tldr') or []
        if not 2 <= len(tldr) <= 6:
            E('tldr: 2–6 punktów')
        body_start = text[:m.end()].count('\n')
        body = text[m.end():]

        # $$…$$ w jednej linii remark-math traktuje jak wzór w tekście (łamie się, nie jest wyśrodkowany)
        for i, line in enumerate(body.split('\n')):
            if re.match(r'^\s*\$\$.+\$\$\s*$', line):
                E('wzór wyświetlany pisz w trzech liniach: $$ / wzór / $$', body_start + i + 1)

        # wzory
        sources = [(f'tldr[{i}]', t) for i, t in enumerate(tldr)] + [('treść', body)]
        for where, s in sources:
            for k, mm in enumerate(MATH.finditer(s)):
                disp = mm.group(1) is not None
                tex = mm.group(1) if disp else mm.group(2)
                ln = body_start + s[:mm.start()].count('\n') + 1 if where == 'treść' else None
                math_jobs.append({'key': f'{fn}:{ln or where}', 'tex': tex, 'display': disp, 'engines': ['katex']})
                if not disp and '\n\n' in tex:
                    E('wzór $…$ przechodzi przez pustą linię', ln)
            rest = re.sub(r'\\\$', '', MATH.sub('', s))
            if '$' in rest:
                E(f'niesparowany $ w {where}')

        # bloki
        stack, ids = [], []
        lines = body.split('\n')
        for i, line in enumerate(lines):
            ln = body_start + i + 1
            f = FENCE.match(line)
            if not f:
                continue
            colons, name, rest = len(f.group(1)), f.group(2), f.group(3)
            if not name:
                if not stack:
                    E('zamknięcie bloku bez otwarcia', ln)
                elif stack[-1]['colons'] != colons:
                    E(f"zamknięcie {':' * colons} nie pasuje do :::{stack[-1]['name']} z linii {stack[-1]['ln']}", ln)
                    stack.pop()
                else:
                    b = stack.pop()
                    if b['name'] == 'zadanie' and not ({'wynik', 'rozwiazanie'} & b['children']):
                        E(f"zadanie {b['attrs'].get('id')} bez :::wynik ani :::rozwiazanie", b['ln'])
                continue
            attrs = parse_attrs(rest)
            if name in REVEALS:
                if not stack or stack[-1]['name'] not in ('zadanie', 'przyklad'):
                    E(f':::{name} poza zadaniem/przykładem', ln)
                else:
                    stack[-1]['children'].add(name)
            elif name in BLOCKS:
                if stack and stack[-1]['name'] not in ('zadanie', 'przyklad'):
                    W(f":::{name} zagnieżdżony w :::{stack[-1]['name']}", ln)
                if name == 'zadanie' and colons < 4:
                    E('zadanie otwieraj czterema dwukropkami (::::zadanie), bo zawiera bloki w środku', ln)
            else:
                E(f'nieznany blok :::{name}', ln)
            if 'id' in attrs:
                bid = attrs['id']
                if not re.match(rf'^{re.escape(blok)}-[a-z0-9-]+$', bid):
                    E(f'id {bid}: format {blok}-…', ln)
                if bid in all_ids:
                    E(f'id {bid} powtórzone (też {all_ids[bid]})', ln)
                all_ids[bid] = f'{fn}:{ln}'
                ids.append((bid, name, attrs, ln))
            elif name in ('zadanie', 'przyklad'):
                E(f'{name} bez id', ln)
            stack.append({'colons': colons, 'name': name, 'ln': ln, 'attrs': attrs, 'children': set()})
        for b in stack:
            E(f":::{b['name']} niezamknięty", b['ln'])
        per_blok_ids.setdefault(blok, set()).update(x[0] for x in ids)

        # weryfikacja
        need = [(bid, ln) for bid, name, attrs, ln in ids
                if name in ('zadanie', 'przyklad') and attrs.get('weryfikacja') != 'brak']
        vpath = os.path.join(ALG, 'weryfikacja', f'{blok}.py')
        checks = {}
        if os.path.exists(vpath):
            try:
                spec = importlib.util.spec_from_file_location(f'weryf_{blok}', vpath)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                checks = {k: v for k, v in vars(mod).items() if k.startswith('check_') and callable(v)}
            except Exception:
                E(f'weryfikacja/{blok}.py nie ładuje się:\n' + traceback.format_exc(limit=2))
        for bid, ln in need:
            if 'check_' + bid.replace('-', '_') not in checks:
                E(f'brak weryfikacji check_{bid.replace("-", "_")} w weryfikacja/{blok}.py '
                  f'(albo atrybut weryfikacja=brak)', ln)
        known = {'check_' + bid.replace('-', '_') for bid, *_ in ids}
        for name, fnc in checks.items():
            if name not in known:
                W(f'weryfikacja/{blok}.py: {name} nie odpowiada żadnemu blokowi')
            try:
                fnc()
            except Exception:
                E(f'weryfikacja {name} nie przeszła:\n' + traceback.format_exc(limit=2))
    return per_blok_ids, len(files)
