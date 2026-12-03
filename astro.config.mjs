import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import remarkMath from 'remark-math';
import remarkDirective from 'remark-directive';
import rehypeKatex from 'rehype-katex';
import remarkAlgebraBlocks from './src/lib/algebra/remark-blocks.mjs';

export default defineConfig({
  site: 'https://agh.bstrama.com',
  output: 'static',
  trailingSlash: 'never',
  build: { format: 'file' },
  devToolbar: { enabled: false },
  markdown: {
    // Lekcje algebry (algebra/lekcje/*.md): wzory $…$ / $$…$$, bloki :::def, ::::zadanie itd.
    processor: unified({
      remarkPlugins: [remarkMath, remarkDirective, remarkAlgebraBlocks],
      rehypePlugins: [[rehypeKatex, { strict: 'error' }]],
    }),
  },
  vite: {
    server: { allowedHosts: ['terminal.local'] },
  },
});
