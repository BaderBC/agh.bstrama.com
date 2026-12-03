// Fiszki na stronie: ta sama mini-składnia co w algebra/tools/lib/markup.py (Anki),
// tylko wzory \( \) / \[ \] renderuje KaTeX zamiast MathJax.
import katex from 'katex';

const MATH_RE = /(\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])/g;
const CLOZE_RE = /\{\{c(\d+)::([\s\S]*?)(?:::([\s\S]*?))?\}\}/g;

const tex = (seg) =>
  katex.renderToString(seg.slice(2, -2), { displayMode: seg.startsWith('\\['), throwOnError: false, strict: 'ignore' });
const inline = (t) => t.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');

export function toHtml(s) {
  if (!s) return '';
  const segs = [];
  const txt = s.replace(/^\n+|\n+$/g, '').replace(MATH_RE, (m) => `\u0000${segs.push(m) - 1}\u0000`);
  const kind = (l) => (/^\s*-\s+/.test(l) ? 'ul' : /^\s*\d+\.\s+/.test(l) ? 'ol' : 'p');
  const out = [];
  for (const block of txt.split(/\n\s*\n/)) {
    const runs = [];
    for (const l of block.split('\n').map((x) => x.trimEnd()).filter((x) => x.trim())) {
      const k = kind(l);
      if (runs.length && runs.at(-1)[0] === k) runs.at(-1)[1].push(l);
      else runs.push([k, [l]]);
    }
    for (const [k, ls] of runs) {
      if (k === 'p') out.push(`<div class="p">${ls.map(inline).join('<br>')}</div>`);
      else {
        const strip = k === 'ul' ? /^\s*-\s+/ : /^\s*\d+\.\s+/;
        out.push(`<${k}>${ls.map((l) => `<li>${inline(l.replace(strip, ''))}</li>`).join('')}</${k}>`);
      }
    }
  }
  // „\(x\):” -> wzór „x\text{:}”: interpunkcja zostaje przy wzorze (jak w lekcjach)
  return out
    .join('')
    .replace(/\u0000(\d+)\u0000([.,:;!?)]+)/g, (_, i, p) => {
      const seg = segs[Number(i)];
      return seg.startsWith('\\(') ? tex(`${seg.slice(0, -2)}\\text{${p}}\\)`) : tex(seg) + p;
    })
    .replace(/\u0000(\d+)\u0000/g, (_, i) => tex(segs[Number(i)]));
}

const TYPY = { definicja: 'Definicja', twierdzenie: 'Twierdzenie', metoda: 'Metoda', rachunek: 'Rachunek', pulapka: 'Pułapka' };

/** Karta -> { id, typ, typLabel, front, back, extra, src } (HTML). Luki: przód z [hint|…], tył z wyróżnieniem. */
export function renderCard(c) {
  let front, back;
  if (c.tekst) {
    front = toHtml(c.tekst.replace(CLOZE_RE, (_, n, content, hint) => `<span class="cloze">[${hint || '…'}]</span>`));
    back = toHtml(c.tekst.replace(CLOZE_RE, (_, n, content) => `<span class="cloze">${content}</span>`));
  } else {
    front = toHtml(c.pytanie);
    back = toHtml(c.odpowiedz);
  }
  return { id: c.id, typ: c.typ, typLabel: TYPY[c.typ] ?? c.typ, front, back, extra: toHtml(c.dodatkowo), src: toHtml(c.zrodlo) };
}
