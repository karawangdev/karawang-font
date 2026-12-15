import type { APIRoute } from 'astro';
import { FONT_WEIGHTS, REPO_URL, SITE_ORIGIN } from '../data/fontCatalog';

export const prerender = true;

export const GET: APIRoute = () => {
  const styleLines = FONT_WEIGHTS.map(
    (w) => `- **${w.styleName}** (${w.weightValue}): ${SITE_ORIGIN}/fonts/woff2/${w.fileStem}.woff2`
  ).join('\n');

  const body = `# KarawangSans

> Font geometric sans-serif open-source (SIL OFL 1.1) dari KarawangDev dengan chamfer industrial 45° dan disambiguasi huruf I / l / 1.

- Website: ${SITE_ORIGIN}/
- Type Tester: ${SITE_ORIGIN}/tester
- 14 Styles Download: ${SITE_ORIGIN}/weights
- CDN & Docs: ${SITE_ORIGIN}/docs
- CSS Stylesheet CDN: ${SITE_ORIGIN}/fonts/css/karawang-sans.css
- Sitemap: ${SITE_ORIGIN}/sitemap.xml
- GitHub Repository: ${REPO_URL}
- Parent Community: https://karawangdev.com/
- Color Theme Companion: https://theme.karawangdev.com/

## 14 Styles Tersedia (WOFF2 / TTF / OTF)
${styleLines}
`;

  return new Response(body, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
};
