# Contributing to KarawangSans

Thank you for your interest in contributing to **KarawangSans**!

## Getting Started

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/karawangdev/karawang-font.git
   cd karawang-font
   ```
2. Clone the upstream font source:
   ```bash
   git clone --depth 1 https://github.com/tokotype/PlusJakartaSans.git upstream
   ```
3. Set up the Python environment and install dependencies:
   ```bash
   uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt
   ```

## Making Changes

- Font customization logic lives in `scripts/customize.py`.
- Build pipeline lives in `scripts/build.py`.
- Run the build to regenerate `dist/` outputs:
  ```bash
  .venv/bin/python scripts/build.py
  ```
- Preview your changes in `index.html`.

## Pull Requests

- Keep changes focused and clearly described.
- Include regenerated `dist/` files only when your changes affect font output.
- All contributions are licensed under the [SIL Open Font License 1.1](./OFL.txt).
