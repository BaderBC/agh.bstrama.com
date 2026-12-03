import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const lekcje = defineCollection({
  loader: glob({ pattern: '*.md', base: './algebra/lekcje' }),
  schema: z.object({
    blok: z.enum(['0', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'X']),
    minuty: z.number().int().positive(),
    tldr: z.array(z.string()).min(2).max(6),
    szkic: z.boolean().default(false),
  }),
});

const karta = z.object({
  id: z.string(),
  typ: z.enum(['definicja', 'twierdzenie', 'metoda', 'rachunek', 'pulapka']),
  pytanie: z.string().optional(),
  odpowiedz: z.string().optional(),
  tekst: z.string().optional(),
  dodatkowo: z.string().optional(),
  zrodlo: z.string(),
  tagi: z.array(z.string()),
  kotwica: z.string().optional(),
  weryfikacja: z.string().optional(),
});

const karty = defineCollection({
  loader: glob({ pattern: '[0A-HX]_*.yaml', base: './algebra/karty' }),
  schema: z.object({ blok: z.string(), karty: z.array(karta) }),
});

export const collections = { lekcje, karty };
