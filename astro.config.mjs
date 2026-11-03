import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://agh.bstrama.com',
  output: 'static',
  trailingSlash: 'never',
  build: { format: 'file' },
  devToolbar: { enabled: false },
  vite: {
    server: { allowedHosts: ['terminal.local'] },
  },
});
