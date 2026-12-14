#!/usr/bin/env python3
"""Programmatic glyph customizations for KarawangSans (Developer + Uniform Karawang Chamfers)."""

import math
import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont


def glyph_to_path(font: TTFont, glyph_name: str) -> pathops.Path:
    """Extract a glyph's outlines into a cubic pathops.Path."""
    glyph_set = font.getGlyphSet()
    p = pathops.Path()
    pen = p.getPen()
    if "glyf" in font:
        pen = Qu2CuPen(pen, max_err=0.5)
    glyph_set[glyph_name].draw(pen)
    return p


def path_to_glyph(font: TTFont, glyph_name: str, path: pathops.Path) -> None:
    """Write a pathops.Path back into either a TTF ('glyf') or OTF ('CFF ') font."""
    if "glyf" in font:
        tt_pen = TTGlyphPen(font.getGlyphSet())
        cu2qu_pen = Cu2QuPen(tt_pen, max_err=1.0, reverse_direction=True)
        path.draw(cu2qu_pen)
        font["glyf"][glyph_name] = tt_pen.glyph()
    elif "CFF " in font:
        width = font["hmtx"][glyph_name][0]
        cff = font["CFF "].cff
        top_dict = cff.topDictIndex[0]
        t2_pen = T2CharStringPen(width, None)
        path.draw(t2_pen)
        charstring = t2_pen.getCharString()
        top_dict.CharStrings[glyph_name] = charstring
        charstring.private = top_dict.Private
    else:
        raise ValueError("Unsupported font outline format (expected glyf or CFF)")


def add_rect(path: pathops.Path, x0: float, y0: float, x1: float, y1: float, slant_tan: float = 0.0) -> None:
    """Add a (possibly slanted) clockwise rectangle to a pathops.Path."""
    pen = path.getPen()
    pen.moveTo((x0 + y0 * slant_tan, y0))
    pen.lineTo((x0 + y1 * slant_tan, y1))
    pen.lineTo((x1 + y1 * slant_tan, y1))
    pen.lineTo((x1 + y0 * slant_tan, y0))
    pen.closePath()


def add_triangle(path: pathops.Path, pts: list[tuple[float, float]]) -> None:
    """Add a triangle polygon to a pathops.Path."""
    pen = path.getPen()
    pen.moveTo(pts[0])
    pen.lineTo(pts[1])
    pen.lineTo(pts[2])
    pen.closePath()


def shift_path(path: pathops.Path, dx: float, dy: float = 0.0) -> pathops.Path:
    """Translate a pathops.Path by (dx, dy)."""
    out = pathops.Path()
    tpen = TransformPen(out.getPen(), (1, 0, 0, 1, dx, dy))
    path.draw(tpen)
    return out


def path_union(paths: list[pathops.Path]) -> pathops.Path:
    """Return the boolean union of multiple paths."""
    out = pathops.Path()
    pathops.union(paths, out.getPen())
    return out


def path_difference(base: pathops.Path, cutters: list[pathops.Path]) -> pathops.Path:
    """Subtract cutter paths from base path."""
    out = pathops.Path()
    pathops.difference([base], cutters, out.getPen())
    return out


def measure_stem_width(font: TTFont) -> float:
    """Estimate vertical stem width from 'I'."""
    p = glyph_to_path(font, "I")
    left, bottom, right, top = p.bounds
    slant_tan = math.tan(math.radians(-font["post"].italicAngle))
    return max(36.0, (right - left) - abs(top - bottom) * abs(slant_tan))


def customize_capital_i(font: TTFont, stem_w: float, slant_tan: float, cut: float) -> None:
    """Add balanced top/bottom horizontal serifs with matching chamfered corners to 'I'."""
    p = glyph_to_path(font, "I")
    left, bottom, right, top = p.bounds
    old_w, _ = font["hmtx"]["I"]

    stem_x0 = left
    stem_x1 = stem_x0 + stem_w
    bar_h = max(38.0, min(115.0, stem_w * 0.72))
    overhang = max(48.0, min(78.0, 92.0 - stem_w * 0.14))

    bars = pathops.Path()
    add_rect(bars, stem_x0 - overhang, bottom, stem_x1 + overhang, bottom + bar_h, slant_tan)
    add_rect(bars, stem_x0 - overhang, top - bar_h, stem_x1 + overhang, top, slant_tan)

    combined = path_union([p, bars])
    shift_x = round(overhang * 0.65)
    combined = shift_path(combined, shift_x, 0.0)

    # Matching top-left and bottom-right chamfer on I bars
    l, b, r, t = combined.bounds
    tl_x = l + t * slant_tan
    c = min(cut * 0.65, bar_h * 0.7)
    cuts = pathops.Path()
    add_triangle(cuts, [(tl_x - 2, t + 2), (tl_x + c, t + 2), (tl_x - 2, t - c)])
    add_triangle(cuts, [(r + 2, b - 2), (r - c, b - 2), (r + 2, b + c)])
    combined = path_difference(combined, [cuts])

    new_w = round(old_w + overhang * 1.3)
    new_lsb = round(combined.bounds[0])
    font["hmtx"]["I"] = (new_w, new_lsb)
    path_to_glyph(font, "I", combined)


def customize_lowercase_l(font: TTFont, stem_w: float, slant_tan: float, lc_cut: float) -> None:
    """Add a chamfered bottom-right tail and top-left chamfer to lowercase 'l'."""
    p = glyph_to_path(font, "l")
    left, bottom, right, top = p.bounds
    old_w, _ = font["hmtx"]["l"]

    bar_h = max(38.0, min(115.0, stem_w * 0.72))
    tail_len = max(58.0, min(92.0, 98.0 - stem_w * 0.14))
    chamfer = min(bar_h * 0.70, 46.0)

    tail = pathops.Path()
    x_start = left + stem_w * 0.35
    x_end = left + stem_w + tail_len
    pen = tail.getPen()
    pen.moveTo((x_start, bottom))
    pen.lineTo((x_start, bottom + bar_h))
    pen.lineTo((x_end - chamfer, bottom + bar_h))
    pen.lineTo((x_end, bottom + bar_h - chamfer))
    pen.lineTo((x_end, bottom))
    pen.closePath()

    combined = path_union([p, tail])
    l, b, r, t = combined.bounds
    tl_x = l + t * slant_tan
    cuts = pathops.Path()
    add_triangle(cuts, [(tl_x - 2, t + 2), (tl_x + lc_cut, t + 2), (tl_x - 2, t - lc_cut)])
    combined = path_difference(combined, [cuts])

    new_w = round(old_w + tail_len * 0.75)
    new_lsb = round(combined.bounds[0])
    font["hmtx"]["l"] = (new_w, new_lsb)
    path_to_glyph(font, "l", combined)


def apply_uniform_chamfers(font: TTFont, stem_w: float, slant_tan: float, cut: float, lc_cut: float) -> None:
    """Apply a consistent 45-degree industrial chamfer system across uppercase and lowercase."""
    glyph_order = set(font.getGlyphOrder())

    # Uppercase with top-left vertical stem corner (+ bottom-right on E, K, L, R)
    for ch in ["B", "D", "E", "F", "H", "K", "L", "M", "N", "P", "R"]:
        if ch not in glyph_order:
            continue
        p = glyph_to_path(font, ch)
        l, b, r, t = p.bounds
        tl_x = l + t * slant_tan
        cuts = pathops.Path()
        add_triangle(cuts, [(tl_x - 2, t + 2), (tl_x + cut, t + 2), (tl_x - 2, t - cut)])
        if ch in ["K", "R"]:
            add_triangle(cuts, [(r + 2, b - 2), (r - cut, b - 2), (r + 2, b + cut)])
        elif ch in ["E", "L"]:
            add_triangle(cuts, [(r + 2, b - 2), (r - cut * 0.85, b - 2), (r + 2, b + cut * 0.85)])
        path_to_glyph(font, ch, path_difference(p, [cuts]))

    # Uppercase T, Z
    for ch in ["T", "Z"]:
        if ch not in glyph_order:
            continue
        p = glyph_to_path(font, ch)
        l, b, r, t = p.bounds
        tl_x = l + t * slant_tan
        cuts = pathops.Path()
        add_triangle(cuts, [(tl_x - 2, t + 2), (tl_x + cut * 0.85, t + 2), (tl_x - 2, t - cut * 0.85)])
        if ch == "Z":
            add_triangle(cuts, [(r + 2, b - 2), (r - cut * 0.85, b - 2), (r + 2, b + cut * 0.85)])
        path_to_glyph(font, ch, path_difference(p, [cuts]))

    # Uppercase V, W, X, Y: outer top-left and top-right corners
    for ch in ["V", "W", "X", "Y"]:
        if ch not in glyph_order:
            continue
        p = glyph_to_path(font, ch)
        l, b, r, t = p.bounds
        tl_x = l + t * slant_tan
        tr_x = r
        c = cut * 0.85
        cuts = pathops.Path()
        add_triangle(cuts, [(tl_x - 2, t + 2), (tl_x + c, t + 2), (tl_x - 2, t - c)])
        add_triangle(cuts, [(tr_x + 2, t + 2), (tr_x - c, t + 2), (tr_x + 2, t - c)])
        path_to_glyph(font, ch, path_difference(p, [cuts]))

    # Uppercase G: crossbar tip
    if "G" in glyph_order:
        p = glyph_to_path(font, "G")
        l, b, r, t = p.bounds
        cuts = pathops.Path()
        cross_y = t * 0.54
        c = cut * 0.9
        add_triangle(cuts, [(r + 2, cross_y + 10), (r - c, cross_y + 10), (r + 2, cross_y - c)])
        path_to_glyph(font, "G", path_difference(p, [cuts]))

    # Uppercase A: top-left apex
    if "A" in glyph_order:
        p = glyph_to_path(font, "A")
        l, b, r, t = p.bounds
        cx = (l + r) / 2.0 + (t - b) * 0.5 * slant_tan
        cuts = pathops.Path()
        add_triangle(cuts, [(cx - stem_w * 0.85, t + 2), (cx + cut * 0.45, t + 2), (cx - stem_w * 0.85, t - cut * 0.95)])
        path_to_glyph(font, "A", path_difference(p, [cuts]))

    # Lowercase straight-stem top-left chamfers: b, h, k, m, n, p, r, u
    for ch in ["b", "h", "k", "m", "n", "p", "r", "u"]:
        if ch not in glyph_order:
            continue
        p = glyph_to_path(font, ch)
        l, b, r, t = p.bounds
        tl_x = l + t * slant_tan
        cuts = pathops.Path()
        add_triangle(cuts, [(tl_x - 2, t + 2), (tl_x + lc_cut, t + 2), (tl_x - 2, t - lc_cut)])
        path_to_glyph(font, ch, path_difference(p, [cuts]))

    # Lowercase d: top-right ascender corner
    if "d" in glyph_order:
        p = glyph_to_path(font, "d")
        l, b, r, t = p.bounds
        tr_x = r
        cuts = pathops.Path()
        add_triangle(cuts, [(tr_x + 2, t + 2), (tr_x - lc_cut, t + 2), (tr_x + 2, t - lc_cut)])
        path_to_glyph(font, "d", path_difference(p, [cuts]))

    # Lowercase v, w, x, y, z
    for ch in ["v", "w", "x", "y", "z"]:
        if ch not in glyph_order:
            continue
        p = glyph_to_path(font, ch)
        l, b, r, t = p.bounds
        tl_x = l + t * slant_tan
        cuts = pathops.Path()
        add_triangle(cuts, [(tl_x - 2, t + 2), (tl_x + lc_cut * 0.85, t + 2), (tl_x - 2, t - lc_cut * 0.85)])
        if ch == "z":
            add_triangle(cuts, [(r + 2, b - 2), (r - lc_cut * 0.85, b - 2), (r + 2, b + lc_cut * 0.85)])
        else:
            add_triangle(cuts, [(r + 2, t + 2), (r - lc_cut * 0.85, t + 2), (r + 2, t - lc_cut * 0.85)])
        path_to_glyph(font, ch, path_difference(p, [cuts]))


def apply_customizations(font: TTFont) -> None:
    """Apply all KarawangSans developer & uniform Karawang-chamfer glyph edits."""
    stem_w = measure_stem_width(font)
    slant_tan = math.tan(math.radians(-font["post"].italicAngle))
    cut = max(58.0, min(110.0, stem_w * 0.92))
    lc_cut = cut * 0.72

    customize_capital_i(font, stem_w, slant_tan, cut)
    customize_lowercase_l(font, stem_w, slant_tan, lc_cut)
    apply_uniform_chamfers(font, stem_w, slant_tan, cut, lc_cut)
