"""Buduje talię Anki z algebra/karty/*.yaml.

  python3 algebra/tools/build_deck.py          # -> public/algebra/Algebra.apkg + public/algebra/deck.json
  python3 algebra/tools/build_deck.py --test   # -> algebra/out/Algebra_TEST.apkg (karty testowe)
"""
import argparse
import collections
import datetime
import json
import os
import sys

import genanki

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.cards import ALG, REPO, TOOLS, card_files, deck_id, deck_name, load_all, load_file, source_hash, to_note  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--test', action='store_true')
    a = ap.parse_args()

    if a.test:
        groups = [load_file(os.path.join(TOOLS, 'test', '_test.yaml'))]
        out = os.path.join(ALG, 'out', 'Algebra_TEST.apkg')
    else:
        groups = load_all()
        out = os.path.join(REPO, 'public', 'algebra', 'Algebra.apkg')

    decks, n_notes, n_cards, per_blok = [], 0, 0, collections.Counter()
    for blok, cards in groups:
        name = deck_name(blok)
        d = genanki.Deck(deck_id(name), name)
        for c in cards:
            note = to_note(c)
            d.add_note(note)
            n_notes += 1
            k = len(note.cards)
            n_cards += k
            per_blok[blok] += k
        decks.append(d)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    genanki.Package(decks).write_to_file(out)
    if not a.test:
        manifest = {
            'file': '/algebra/Algebra.apkg',
            'notes': n_notes,
            'cards': n_cards,
            'perBlok': dict(sorted(per_blok.items())),
            'sourceHash': source_hash(),
            'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'),
            'sources': [os.path.relpath(p, REPO) for p in card_files()],
        }
        with open(os.path.join(os.path.dirname(out), 'deck.json'), 'w', encoding='utf-8') as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(f'{os.path.relpath(out, REPO)}: {n_notes} notatek, {n_cards} kart, {len(decks)} talii')


if __name__ == '__main__':
    main()
