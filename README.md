# KarawangSans

**KarawangSans** is a developer-focused geometric sans-serif font with Karawang industrial 45° chamfer accents, forked from [Plus Jakarta Sans](https://github.com/tokotype/PlusJakartaSans) under the SIL Open Font License 1.1.

## Features

- **14 Styles:** ExtraLight (200) through ExtraBold (800) + Italics (`ttf`, `otf`, `woff2`).
- **Uniform 45° Industrial Chamfers:** Consistent chamfered corners across angular uppercase (`A, B, D, E, F, G, H, I, K, L, M, N, P, R, T, V, W, X, Y, Z`) and lowercase (`b, d, h, k, l, m, n, p, r, u, v, w, x, y, z`) letters.
- **Developer Legibility:** Barred capital `I` and tailed lowercase `l` for clear `I / l / 1` disambiguation.

## Structure

```
karawang-font/
├── dist/
│   ├── css/karawang-sans.css
│   ├── otf/
│   ├── ttf/
│   └── woff2/
├── scripts/
│   ├── build.py
│   └── customize.py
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

## Web Usage

```html
<link rel="stylesheet" href="dist/css/karawang-sans.css" />
<style>
  body { font-family: 'KarawangSans', sans-serif; }
</style>
```

## License

Licensed under the **SIL Open Font License, Version 1.1**. See [OFL.txt](./OFL.txt).
Forked from Plus Jakarta Sans (Copyright 2020 The Plus Jakarta Sans Project Authors).
