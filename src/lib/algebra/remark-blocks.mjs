// Zamienia dyrektywy z lekcji algebry na bloki HTML.
//
//   :::def[Grupa]{#A-grupa src="W2, slajd 4"}      Definicja
//   :::tw[Kroneckera-Capellego]{rodzaj="Stwierdzenie" src="W9"}
//   :::intuicja / :::uwaga / :::pulapka / :::metoda
//   :::przyklad[…]{#A-p1}                          Przykład N (rozwiązanie widoczne)
//   ::::zadanie{#A-z1 poziom=2 lista="L1/2"}       Zadanie N (więcej dwukropków niż w środku)
//   :::wskazowka / :::wynik / :::rozwiazanie         -> rozwijane <details>
import { visit } from 'unist-util-visit';

const BLOCKS = {
  def: 'Definicja',
  tw: 'Twierdzenie',
  intuicja: 'Intuicja',
  uwaga: 'Uwaga',
  pulapka: 'Pułapka',
  metoda: 'Metoda',
  przyklad: 'Przykład',
  zadanie: 'Zadanie',
};
const REVEALS = { wskazowka: 'Wskazówka', wynik: 'Wynik', rozwiazanie: 'Rozwiązanie' };
const PUNCT = /^[.,:;!?)]+/;
const LEVELS = { 1: 'podstawowe', 2: 'kolokwialne', 3: 'trudniejsze' };

const span = (cls, children) => ({ type: 'paragraph', data: { hName: 'span', hProperties: { className: [cls] } }, children });
const text = (value) => ({ type: 'text', value });

export default function remarkAlgebraBlocks() {
  return (tree, file) => {
    const counters = { zadanie: 0, przyklad: 0 };
    visit(tree, (node, index, parent) => {
      if (node.type === 'inlineMath') {
        // „$x$:” -> „$x\text{:}$”: interpunkcja zostaje przy wzorze, a wzór dalej łamie się w środku
        const next = parent.children[index + 1];
        const p = next?.type === 'text' && next.value.match(PUNCT);
        if (p) {
          node.value += `\\text{${p[0]}}`;
          if (node.data?.hChildren?.[0]) node.data.hChildren[0].value = node.value;
          next.value = next.value.slice(p[0].length);
        }
        return;
      }
      if (node.type === 'textDirective' || node.type === 'leafDirective') {
        // np. „10:30” albo „f:X” poza wzorem — przywróć zwykły tekst
        const raw = (node.type === 'leafDirective' ? '::' : ':') + node.name;
        parent.children.splice(index, 1, text(raw), ...(node.children || []));
        return index;
      }
      if (node.type !== 'containerDirective') return;
      const name = node.name;
      const attrs = node.attributes || {};

      if (REVEALS[name]) {
        node.data = { hName: 'details', hProperties: { className: ['reveal', `reveal-${name}`] } };
        node.children.unshift({ type: 'paragraph', data: { hName: 'summary' }, children: [text(REVEALS[name])] });
        return;
      }
      if (!BLOCKS[name]) {
        file.fail(`Nieznany blok :::${name}`, node);
        return;
      }
      let labelChildren = [];
      if (node.children[0]?.data?.directiveLabel) labelChildren = node.children.shift().children;

      let tag = attrs.rodzaj || BLOCKS[name];
      if (name in counters) tag = `${tag} ${++counters[name]}`;
      const head = [span('blk-tag', [text(tag)])];
      if (labelChildren.length) head.push(span('blk-title', labelChildren));
      const meta = [];
      if (name === 'zadanie' && LEVELS[attrs.poziom]) meta.push(LEVELS[attrs.poziom]);
      if (attrs.lista) meta.push(`por. ${attrs.lista}`);
      if (attrs.src) meta.push(attrs.src);
      if (meta.length) head.push(span('blk-src', [text(meta.join(' · '))]));

      node.children.unshift({ type: 'paragraph', data: { hName: 'div', hProperties: { className: ['blk-h'] } }, children: head });
      node.data = {
        hName: 'section',
        hProperties: { className: ['blk', `blk-${name}`], ...(attrs.id ? { id: attrs.id } : {}) },
      };
    });
  };
}
