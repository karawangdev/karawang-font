import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://font.karawangdev.com',
  output: 'static',
  outDir: './site-dist',
  build: {
    format: 'file',
    inlineStylesheets: 'always',
  },
});
