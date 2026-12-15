<p align="center">
  <img src="./assets/banner.png" alt="KarawangSans Banner" width="100%" />
</p>

<h1 align="center">KarawangSans</h1>

<p align="center">
  <strong>Developer-focused geometric sans-serif font with Karawang industrial 45° chamfer accents.</strong><br />
  Forked from <a href="https://github.com/tokotype/PlusJakartaSans">Plus Jakarta Sans</a> under the SIL Open Font License 1.1.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Styles-14%20(7%20Weights%20%2B%20Italics)-38BDF8?style=flat-square" alt="14 Styles" />
  <img src="https://img.shields.io/badge/Formats-TTF%20%7C%20OTF%20%7C%20WOFF2-A78BFA?style=flat-square" alt="Formats" />
  <img src="https://img.shields.io/badge/License-SIL%20OFL%201.1-FBBF24?style=flat-square" alt="SIL OFL 1.1" />
</p>

---

## Type Specimen

<p align="center">
  <img src="./assets/specimen.png" alt="KarawangSans Type Specimen" width="100%" />
</p>

## Features

- **14 Styles:** ExtraLight (200) through ExtraBold (800) + matching Italics in `ttf`, `otf`, and `woff2`.
- **Uniform 45° Industrial Chamfers:** Consistent chamfered corners across angular uppercase (`A, B, D, E, F, G, H, I, K, L, M, N, P, R, T, V, W, X, Y, Z`) and lowercase (`b, d, h, k, l, m, n, p, r, u, v, w, x, y, z`) letters.
- **Developer Legibility:** Barred capital `I` and tailed lowercase `l` for clear `I / l / 1` disambiguation.
- **Interactive Playground:** Open [`index.html`](./index.html) in any browser to test weights, sizes, and side-by-side comparisons.

## Available Weights & Styles

| Weight | Value | Upright | Italic |
| :--- | :---: | :--- | :--- |
| ExtraLight | `200` | `KarawangSans-ExtraLight` | `KarawangSans-ExtraLightItalic` |
| Light | `300` | `KarawangSans-Light` | `KarawangSans-LightItalic` |
| Regular | `400` | `KarawangSans-Regular` | `KarawangSans-Italic` |
| Medium | `500` | `KarawangSans-Medium` | `KarawangSans-MediumItalic` |
| SemiBold | `600` | `KarawangSans-SemiBold` | `KarawangSans-SemiBoldItalic` |
| Bold | `700` | `KarawangSans-Bold` | `KarawangSans-BoldItalic` |
| ExtraBold | `800` | `KarawangSans-ExtraBold` | `KarawangSans-ExtraBoldItalic` |

## Web Usage

### Via CDN (jsDelivr)

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@karawangdev/karawang-sans/dist/css/karawang-sans.css" />
<style>
  body {
    font-family: 'KarawangSans', sans-serif;
  }
</style>
```

### Via npm

```bash
npm install @karawangdev/karawang-sans
```

```js
import '@karawangdev/karawang-sans';
```

## Repository Structure

```text
karawang-font/
├── assets/
│   ├── banner.png
│   └── specimen.png
├── dist/
│   ├── css/karawang-sans.css
│   ├── otf/
│   ├── ttf/
│   └── woff2/
├── scripts/
│   ├── build.py
│   └── customize.py
├── CONTRIBUTING.md
├── index.html          # Interactive playground & comparison
├── requirements.txt
└── OFL.txt
```

## Build from Source

```bash
git clone --depth 1 https://github.com/tokotype/PlusJakartaSans.git upstream
uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python scripts/build.py
```

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) before submitting a pull request.

## License

Licensed under the **SIL Open Font License, Version 1.1**. See [OFL.txt](./OFL.txt).  
Forked from Plus Jakarta Sans (Copyright 2020 The Plus Jakarta Sans Project Authors).
