r"""Mini-markup dla kart: chroni wzory MathJax, zamienia proste formatowanie na HTML.

Obsługiwane w tekście (poza wzorami):
  **pogrubienie**
  linie "- x"      -> lista punktowana
  linie "1. x"     -> lista numerowana
  pusta linia      -> nowy akapit; pojedynczy enter -> <br>
Wzory: \( ... \) oraz \[ ... \]. We wzorach & < > są escapowane do HTML (Anki trzyma pola jako HTML).
"""
import re

MATH_RE = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])', re.S)
PH = '\x00{}\x00'
PH_RE = re.compile(r'\x00(\d+)\x00')


def split_math(s):
    """Zwraca (tekst z placeholderami, lista segmentów math)."""
    segs = []

    def repl(m):
        segs.append(m.group(0))
        return PH.format(len(segs) - 1)

    return MATH_RE.sub(repl, s), segs


def math_segments(s):
    return MATH_RE.findall(s or '')


def escape_math(seg):
    return seg.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _inline(t):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)


def to_html(s):
    if not s:
        return ''
    s = s.strip('\n')
    txt, segs = split_math(s)
    blocks = re.split(r'\n\s*\n', txt)
    out = []
    def kind(l):
        if re.match(r'^\s*-\s+', l):
            return 'ul'
        if re.match(r'^\s*\d+\.\s+', l):
            return 'ol'
        return 'p'

    for b in blocks:
        lines = [l.rstrip() for l in b.split('\n') if l.strip() != '']
        # grupuj kolejne linie tego samego rodzaju (tekst / lista punktowana / lista numerowana)
        runs = []
        for l in lines:
            k = kind(l)
            if runs and runs[-1][0] == k:
                runs[-1][1].append(l)
            else:
                runs.append((k, [l]))
        for k, ls in runs:
            if k == 'ul':
                items = [re.sub(r'^\s*-\s+', '', l) for l in ls]
                out.append('<ul>' + ''.join(f'<li>{_inline(i)}</li>' for i in items) + '</ul>')
            elif k == 'ol':
                items = [re.sub(r'^\s*\d+\.\s+', '', l) for l in ls]
                out.append('<ol>' + ''.join(f'<li>{_inline(i)}</li>' for i in items) + '</ol>')
            else:
                out.append('<div class="p">' + '<br>'.join(_inline(l) for l in ls) + '</div>')
    html = ''.join(out)
    # wzór + przylegająca interpunkcja w jednym nierozdzielnym kawałku
    html = re.sub(r'\x00(\d+)\x00([.,:;!?)]+)',
                  lambda m: f'<span class="nw">{escape_math(segs[int(m.group(1))])}{m.group(2)}</span>', html)
    return PH_RE.sub(lambda m: escape_math(segs[int(m.group(1))]), html)


def plain_words(s):
    """Liczba słów poza wzorami (do lintera)."""
    txt, _ = split_math(s or '')
    txt = PH_RE.sub(' ', txt)
    return len(re.findall(r'\w+', txt))
