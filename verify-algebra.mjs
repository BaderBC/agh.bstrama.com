// Testy sekcji /algebra.
//   node verify-algebra.mjs          talia zgodna ze źródłami, spójność bloki.json / lekcje / karty
//   node verify-algebra.mjs --dist   dodatkowo zbudowane strony (po `astro build`)
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';

const root = path.dirname(fileURLToPath(import.meta.url));
const p = (...xs) => path.join(root, ...xs);
const bloki = JSON.parse(fs.readFileSync(p('algebra/bloki.json'), 'utf8'));

// 1. talia: public/algebra/deck.json musi pasować do kart i kodu budującego (ten sam hash co build_deck.py)
const cardFiles = fs.readdirSync(p('algebra/karty')).filter((f) => /^[0A-HX]_.*\.yaml$/.test(f)).sort()
  .map((f) => p('algebra/karty', f));
const hashed = [...cardFiles, ...['anki.css', 'cards.py', 'markup.py'].map((f) => p('algebra/tools/lib', f)), p('algebra/bloki.json')];
const h = crypto.createHash('sha256');
for (const f of hashed) {
  h.update(path.relative(root, f));
  h.update(fs.readFileSync(f));
}
const deckJson = p('public/algebra/deck.json');
if (cardFiles.length) {
  assert.ok(fs.existsSync(deckJson), 'Brak public/algebra/deck.json: python3 algebra/tools/build_deck.py');
  const deck = JSON.parse(fs.readFileSync(deckJson, 'utf8'));
  assert.equal(deck.sourceHash, h.digest('hex'), 'Talia nieaktualna względem kart: python3 algebra/tools/build_deck.py');
  const apkg = fs.readFileSync(p('public/algebra/Algebra.apkg'));
  assert.equal(apkg.subarray(0, 2).toString(), 'PK', 'Algebra.apkg nie jest archiwum zip');
  assert.ok(deck.cards >= deck.notes && deck.notes > 0);
}

// 2. lekcje: nazwa pliku = slug bloku, blok istnieje
const lessons = fs.readdirSync(p('algebra/lekcje')).filter((f) => f.endsWith('.md')).map((f) => {
  const text = fs.readFileSync(p('algebra/lekcje', f), 'utf8');
  const blok = text.match(/^blok:\s*"?([0A-HX])"?\s*$/m)?.[1];
  const szkic = /^szkic:\s*true\s*$/m.test(text);
  return { f, blok, szkic, slug: f.replace(/\.md$/, '') };
});
for (const l of lessons) {
  const b = bloki.find((x) => x.blok === l.blok);
  assert.ok(b, `${l.f}: nieznany blok`);
  assert.equal(l.slug, b.slug, `${l.f}: nazwa pliku powinna być ${b.slug}.md`);
}
assert.equal(new Set(bloki.map((b) => b.slug)).size, bloki.length, 'Powtórzony slug w bloki.json');

// 3. zbudowane strony
if (process.argv.includes('--dist')) {
  const html = (rel) => fs.readFileSync(p('dist', rel), 'utf8');
  const index = html('algebra.html');
  if (cardFiles.length) assert.ok(index.includes('/algebra/Algebra.apkg'), 'Brak linku do talii');
  assert.ok(fs.existsSync(p('dist/algebra/Algebra.apkg')), 'Talia nie trafiła do dist');
  const drafts = process.env.ALGEBRA_SZKICE === '1';
  for (const l of lessons) {
    const file = p('dist/algebra', `${l.slug}.html`);
    if (l.szkic && !drafts) {
      assert.ok(!fs.existsSync(file), `${l.slug}: szkic nie powinien być zbudowany`);
      continue;
    }
    const page = fs.readFileSync(file, 'utf8');
    const visible = page.replace(/<annotation[\s\S]*?<\/annotation>/g, '').replace(/<[^>]+>/g, ' ');
    assert.ok(!page.includes('katex-error'), `${l.slug}: błąd KaTeX`);
    for (const bad of [':::', '$$', 'undefined', 'NaN', '{{c']) assert.ok(!visible.includes(bad), `${l.slug}: „${bad}” w treści`);
    assert.ok(index.includes(`/algebra/${l.slug}`), `${l.slug}: brak na liście lekcji`);
  }
}
console.log(`PASS algebra: ${lessons.length} lekcji, ${cardFiles.length} plików kart${process.argv.includes('--dist') ? ', strony OK' : ''}`);
