#!/usr/bin/env python3
"""Build script to fork Plus Jakarta Sans into KarawangSans (TTF, OTF, WOFF2, CSS)."""

from pathlib import Path
from fontTools.ttLib import TTFont

from customize import apply_customizations

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_TTF = ROOT / "upstream" / "fonts" / "ttf"
UPSTREAM_OTF = ROOT / "upstream" / "fonts" / "otf"
DIST_TTF = ROOT / "dist" / "ttf"
DIST_OTF = ROOT / "dist" / "otf"
DIST_WOFF2 = ROOT / "dist" / "woff2"
DIST_CSS = ROOT / "dist" / "css"

FAMILY_NAME = "KarawangSans"
VERSION = "0.2.0"

WEIGHT_MAP = {
    "ExtraLight": (200, "normal"),
    "ExtraLightItalic": (200, "italic"),
    "Light": (300, "normal"),
    "LightItalic": (300, "italic"),
    "Regular": (400, "normal"),
    "Italic": (400, "italic"),
    "Medium": (500, "normal"),
    "MediumItalic": (500, "italic"),
    "SemiBold": (600, "normal"),
    "SemiBoldItalic": (600, "italic"),
    "Bold": (700, "normal"),
    "BoldItalic": (700, "italic"),
    "ExtraBold": (800, "normal"),
    "ExtraBoldItalic": (800, "italic"),
}


def update_name_table(font: TTFont, style_name: str) -> None:
    """Update OpenType name table for KarawangSans while preserving OFL attribution."""
    name_table = font["name"]
    for record in name_table.names:
        text = record.toUnicode()
        nid = record.nameID

        if nid == 0:
            new_text = (
                "Copyright 2026 KarawangDev (KarawangSans); "
                "Forked from Plus Jakarta Sans (Copyright 2020 The Plus Jakarta Sans Project Authors)"
            )
        elif nid in (1, 3, 4, 6, 16):
            new_text = (
                text.replace("Plus Jakarta Sans", FAMILY_NAME)
                .replace("PlusJakartaSans", FAMILY_NAME)
                .replace("TOKO", "KWDV")
            )
        elif nid == 5:
            new_text = f"Version {VERSION}; KarawangSans fork of Plus Jakarta Sans"
        elif nid == 8:
            new_text = "KarawangDev"
        elif nid == 9:
            new_text = "KarawangDev (forked from Gumpita Rahayu / Tokotype)"
        elif nid == 10:
            new_text = (
                "KarawangSans is a developer-focused fork of Plus Jakarta Sans "
                "built for the Karawang developer ecosystem."
            )
        elif nid in (11, 12):
            new_text = "https://github.com/KarawangDev"
        else:
            continue

        record.string = new_text.encode(record.getEncoding())


def build_fonts() -> None:
    """Build TTF, OTF, WOFF2, and CSS outputs for all styles."""
    for d in (DIST_TTF, DIST_OTF, DIST_WOFF2, DIST_CSS):
        d.mkdir(parents=True, exist_ok=True)

    css_rules = [
        "/* KarawangSans - Developer-focused fork of Plus Jakarta Sans (SIL OFL 1.1) */",
        "",
    ]

    for style, (weight, italic_style) in WEIGHT_MAP.items():
        ttf_src = UPSTREAM_TTF / f"PlusJakartaSans-{style}.ttf"
        otf_src = UPSTREAM_OTF / f"PlusJakartaSans-{style}.otf"

        if not ttf_src.exists():
            raise FileNotFoundError(f"Missing upstream TTF: {ttf_src}")

        # Build TTF & WOFF2
        ttf_font = TTFont(ttf_src)
        apply_customizations(ttf_font)
        update_name_table(ttf_font, style)

        ttf_out = DIST_TTF / f"{FAMILY_NAME}-{style}.ttf"
        ttf_font.save(ttf_out)

        woff2_out = DIST_WOFF2 / f"{FAMILY_NAME}-{style}.woff2"
        ttf_font.flavor = "woff2"
        ttf_font.save(woff2_out)
        ttf_font.close()

        # Build OTF
        if otf_src.exists():
            otf_font = TTFont(otf_src)
            apply_customizations(otf_font)
            update_name_table(otf_font, style)
            otf_out = DIST_OTF / f"{FAMILY_NAME}-{style}.otf"
            otf_font.save(otf_out)
            otf_font.close()

        css_rules.append(
            f"@font-face {{\n"
            f"  font-family: '{FAMILY_NAME}';\n"
            f"  src: url('../woff2/{FAMILY_NAME}-{style}.woff2') format('woff2'),\n"
            f"       url('../ttf/{FAMILY_NAME}-{style}.ttf') format('truetype');\n"
            f"  font-weight: {weight};\n"
            f"  font-style: {italic_style};\n"
            f"  font-display: swap;\n"
            f"}}"
        )
        print(f"Built {FAMILY_NAME}-{style} (ttf, otf, woff2)")

    (DIST_CSS / "karawang-sans.css").write_text("\n\n".join(css_rules) + "\n", encoding="utf-8")
    print(f"\nDone! CSS written to {DIST_CSS / 'karawang-sans.css'}")


if __name__ == "__main__":
    build_fonts()
