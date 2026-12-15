import { copyFile, cp, mkdir, rm } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(__dirname, '..');

async function main() {
  const filter = (src) => !src.endsWith('.DS_Store');

  const fontsDest = resolve(ROOT, 'public', 'fonts');
  await rm(fontsDest, { recursive: true, force: true });
  await mkdir(fontsDest, { recursive: true });
  for (const sub of ['css', 'woff2', 'ttf', 'otf']) {
    await cp(resolve(ROOT, 'dist', sub), resolve(fontsDest, sub), {
      recursive: true,
      filter,
    });
  }

  const assetsDest = resolve(ROOT, 'public', 'assets');
  await rm(assetsDest, { recursive: true, force: true });
  await mkdir(assetsDest, { recursive: true });
  await cp(resolve(ROOT, 'assets'), assetsDest, { recursive: true, filter });

  await copyFile(resolve(ROOT, 'OFL.txt'), resolve(ROOT, 'public', 'OFL.txt'));
  console.log('Synced font builds (dist/) and assets/ into public/ for Astro static bundle.');
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
