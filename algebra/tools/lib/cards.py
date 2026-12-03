"""Wczytywanie kart z YAML i definicje typów notatek Anki."""
import glob
import hashlib
import json
import os

import genanki
import yaml

from .markup import to_html

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # algebra/tools
ALG = os.path.dirname(TOOLS)                                            # algebra/
REPO = os.path.dirname(ALG)
KARTY = os.path.join(ALG, 'karty')
SITE = 'https://agh.bstrama.com'
CSS = open(os.path.join(TOOLS, 'lib', 'anki.css'), encoding='utf-8').read()

_B = json.load(open(os.path.join(ALG, 'bloki.json'), encoding='utf-8'))
BLOKI = {b['blok']: b['tytul'] for b in _B}
BLOKI['TEST'] = 'TEST'
SLUG = {b['blok']: b['slug'] for b in _B}
TYPY = {
    'definicja': 'Definicja',
    'twierdzenie': 'Twierdzenie',
    'metoda': 'Metoda',
    'rachunek': 'Rachunek',
    'pulapka': 'Pułapka',
}

META = ('<div class="meta"><span class="chip {{TypID}}">{{Typ}}</span>'
        '<span>{{Blok}}</span></div>')
TAIL = ('{{#Dodatkowo}}<div class="extra"><span class="lbl">Dodatkowo</span>{{Dodatkowo}}</div>{{/Dodatkowo}}'
        '<div class="src">{{Źródło}}{{#Link}} · <a href="{{Link}}">lekcja</a>{{/Link}}</div>')

COMMON = [{'name': 'Dodatkowo'}, {'name': 'Źródło'}, {'name': 'Link'}, {'name': 'Typ'},
          {'name': 'TypID'}, {'name': 'Blok'}, {'name': 'ID'}]

# Stałe ID modeli: NIE ZMIENIAĆ po publikacji talii (inaczej Anki potraktuje je jako nowe typy notatek).
# (1739204301/02 zajęła talia testowa ze starym zestawem pól.)
BASIC = genanki.Model(
    1739204311, 'Algebra – podstawowa',
    fields=[{'name': 'Pytanie'}, {'name': 'Odpowiedź'}] + COMMON,
    templates=[{
        'name': 'Karta',
        'qfmt': '<div class="wrap">' + META + '<div class="q">{{Pytanie}}</div></div>',
        'afmt': '<div class="wrap">' + META + '<div class="q">{{Pytanie}}</div>'
                '<hr id="answer"><div class="a">{{Odpowiedź}}</div>' + TAIL + '</div>',
    }],
    css=CSS,
)
CLOZE = genanki.Model(
    1739204312, 'Algebra – luki',
    fields=[{'name': 'Tekst'}] + COMMON,
    templates=[{
        'name': 'Luka',
        'qfmt': '<div class="wrap">' + META + '<div class="q">{{cloze:Tekst}}</div></div>',
        'afmt': '<div class="wrap">' + META + '<div class="q">{{cloze:Tekst}}</div>' + TAIL + '</div>',
    }],
    css=CSS,
    model_type=genanki.Model.CLOZE,
)


def deck_name(blok):
    if blok == 'TEST':
        return 'Algebra TEST (usuń po sprawdzeniu)'
    return f'Algebra::{blok} {BLOKI[blok]}'


def deck_id(name):
    return int(hashlib.sha1(name.encode()).hexdigest()[:12], 16)


def card_files():
    return sorted(glob.glob(os.path.join(KARTY, '[0A-HX]_*.yaml')))


def load_file(path):
    with open(path, encoding='utf-8') as f:
        data = yaml.safe_load(f)
    blok = data['blok']
    cards = data.get('karty') or []
    for i, c in enumerate(cards):
        c['_blok'] = blok
        c['_file'] = os.path.basename(path)
        c['_idx'] = i
    return blok, cards


def load_all():
    return [load_file(p) for p in card_files()]


def source_hash():
    """Hash wszystkiego, co wpływa na .apkg (karty + kod budujący)."""
    h = hashlib.sha256()
    files = card_files() + [os.path.join(TOOLS, 'lib', f) for f in ('anki.css', 'cards.py', 'markup.py')] \
        + [os.path.join(ALG, 'bloki.json')]
    for p in files:
        h.update(os.path.relpath(p, REPO).encode())
        h.update(open(p, 'rb').read())
    return h.hexdigest()


def auto_tags(c):
    tags = list(c.get('tagi') or [])
    tags.append(f"blok::{c['_blok']}")
    tags.append(f"typ::{c['typ']}")
    if any(t.startswith('wyklad::') for t in tags) and 'zrodlo::uzupelnienie' not in tags:
        tags.append('zrodlo::wyklad')
    return sorted(set(tags))


def link(c):
    blok = c['_blok']
    if blok not in SLUG:
        return ''
    return f"{SITE}/algebra/{SLUG[blok]}" + (f"#{c['kotwica']}" if c.get('kotwica') else '')


def to_note(c):
    blok = c['_blok']
    common = [to_html(c.get('dodatkowo')), to_html(c.get('zrodlo')), link(c), TYPY[c['typ']], c['typ'],
              BLOKI[blok], c['id']]
    if 'tekst' in c:
        model, fields = CLOZE, [to_html(c['tekst'])] + common
    else:
        model, fields = BASIC, [to_html(c['pytanie']), to_html(c['odpowiedz'])] + common
    return genanki.Note(model=model, fields=fields, tags=auto_tags(c), guid=genanki.guid_for(c['id']))
