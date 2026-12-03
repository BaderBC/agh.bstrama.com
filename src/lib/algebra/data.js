import fs from 'node:fs';
import path from 'node:path';
import { getCollection } from 'astro:content';
import bloki from '../../../algebra/bloki.json' with { type: 'json' };

export { bloki };

// Szkice (szkic: true) są widoczne tylko w `astro dev` albo przy ALGEBRA_SZKICE=1.
const showDrafts = import.meta.env.DEV || process.env.ALGEBRA_SZKICE === '1';

export async function lessons() {
  const all = await getCollection('lekcje', (e) => showDrafts || !e.data.szkic);
  const order = (l) => bloki.findIndex((b) => b.blok === l.data.blok);
  return all.sort((a, b) => order(a) - order(b));
}

export const blokInfo = (blok) => bloki.find((b) => b.blok === blok);

export async function cardsFor(blok) {
  const files = await getCollection('karty');
  return files.filter((f) => f.data.blok === blok).flatMap((f) => f.data.karty);
}

export function deckInfo() {
  try {
    // build uruchamiany z katalogu repo (import.meta.url wskazuje na zbundlowany chunk, nie na src/)
    return JSON.parse(fs.readFileSync(path.join(process.cwd(), 'public/algebra/deck.json'), 'utf8'));
  } catch {
    return null;
  }
}

export const kolLabel = (k) => (k.length === 2 ? 'kol. 1 i 2' : `kol. ${k[0]}`);
