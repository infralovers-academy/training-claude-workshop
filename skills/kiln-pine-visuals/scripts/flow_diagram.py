#!/usr/bin/env python3
"""Render a left-to-right process diagram as SVG in the Kiln & Pine style.

Same input, same SVG, every time. Standard library only.

    python3 flow_diagram.py --title "How an order reaches the warehouse" \
        --source order-process.md --out order-process.svg \
        "Order placed" "Payment checked" "Picking"

Every diagram carries "Source: <file name>" in small Moss text, bottom left.
Without --source, the output file name is used.
"""

import argparse
import os
import sys
from xml.sax.saxutils import escape

PINE = "#1F4D3A"
KILN = "#D9682B"
SAND = "#F3EDE2"
CHARCOAL = "#2B2B2B"
MOSS = "#8FA89B"
FONT = '"Helvetica Neue", Helvetica, Arial, sans-serif'

BOX_W, BOX_H, GAP = 190, 96, 56
MARGIN, TITLE_H = 48, 84
MAX_STEPS = 7
CHARS_PER_LINE = 13


def wrap(label):
    """Split a label into at most two lines of roughly CHARS_PER_LINE."""
    words, lines, current = label.split(), [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= CHARS_PER_LINE or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    if len(lines) > 2:
        lines = [lines[0], " ".join(lines[1:])]
    return lines


def render(title, steps, source):
    width = 2 * MARGIN + len(steps) * BOX_W + (len(steps) - 1) * GAP
    height = TITLE_H + BOX_H + 2 * MARGIN
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" font-family=\'{FONT}\'>',
        f'<rect width="{width}" height="{height}" fill="{SAND}"/>',
        f'<rect x="0" y="0" width="{width}" height="8" fill="{KILN}"/>',
        f'<text x="{MARGIN}" y="{MARGIN + 18}" font-size="28" font-weight="700" '
        f'fill="{PINE}">{escape(title)}</text>',
        "<defs>",
        f'<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" '
        f'markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{MOSS}"/></marker>',
        "</defs>",
    ]
    top = MARGIN + TITLE_H
    for i, step in enumerate(steps):
        x = MARGIN + i * (BOX_W + GAP)
        last = i == len(steps) - 1
        fill = KILN if last else PINE
        out.append(f'<g id="step-{i + 1}">')
        out.append(
            f'<rect x="{x}" y="{top}" width="{BOX_W}" height="{BOX_H}" rx="14" fill="{fill}"/>'
        )
        lines = wrap(step)
        first_y = top + BOX_H / 2 - (len(lines) - 1) * 13 + 7
        for n, line in enumerate(lines):
            out.append(
                f'<text x="{x + BOX_W / 2}" y="{first_y + n * 26}" font-size="21" '
                f'font-weight="600" fill="{SAND}" text-anchor="middle">{escape(line)}</text>'
            )
        out.append("</g>")
        if not last:
            x1 = x + BOX_W + 6
            x2 = x + BOX_W + GAP - 6
            y = top + BOX_H / 2
            out.append(
                f'<line id="edge-{i + 1}" x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" '
                f'stroke="{MOSS}" stroke-width="4" marker-end="url(#arrow)"/>'
            )
    out.append(
        f'<text id="source" x="{MARGIN}" y="{height - 18}" font-size="13" '
        f'fill="{MOSS}">Source: {escape(source)}</text>'
    )
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("steps", nargs="+", help="the steps, in order")
    parser.add_argument("--title", required=True, help="diagram title, sentence case")
    parser.add_argument("--out", required=True, help="SVG file to write")
    parser.add_argument(
        "--source",
        help="file the steps came from, shown bottom left (default: the --out file name)",
    )
    args = parser.parse_args()

    steps = [s.strip() for s in args.steps if s.strip()]
    if not 2 <= len(steps) <= MAX_STEPS:
        sys.exit(f"Need 2 to {MAX_STEPS} steps, got {len(steps)}. Merge or drop steps.")

    source = os.path.basename((args.source or "").strip() or args.out)

    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(render(args.title.strip(), steps, source))
    print(f"Wrote {args.out} ({len(steps)} steps)")


if __name__ == "__main__":
    main()
