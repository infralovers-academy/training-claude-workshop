#!/usr/bin/env python3
"""Render a Markdown outline as a single-file HTML slide deck in the Kiln & Pine style.

Same outline, same deck, every time. Standard library only.

    python3 slide_deck.py outline.md --out deck.html

Outline format: "# Deck title", optional subtitle line, then "## Slide title"
per slide with "- bullets" or "![](file.svg)" lines. Arrow keys or a click
move between slides.
"""

import argparse
import os
import re
import sys
from html import escape

PINE = "#1F4D3A"
KILN = "#D9682B"
SAND = "#F3EDE2"
CHARCOAL = "#2B2B2B"
MOSS = "#8FA89B"
FONT = '"Helvetica Neue", Helvetica, Arial, sans-serif'
MAX_BULLETS = 4

CSS = f"""
* {{ box-sizing: border-box; margin: 0; }}
html, body {{ height: 100%; background: {CHARCOAL}; }}
body {{ font-family: {FONT}; display: grid; place-items: center; }}
.slide {{ display: none; width: min(100vw, 177.78vh); aspect-ratio: 16 / 9;
  background: {SAND}; color: {CHARCOAL}; padding: 6% 7%; position: relative;
  border-top: 1.2vh solid {KILN}; }}
.slide.active {{ display: flex; flex-direction: column; }}
h1 {{ color: {PINE}; font-size: 6.5vh; line-height: 1.15; }}
h2 {{ color: {PINE}; font-size: 5vh; margin-bottom: 5vh; }}
.subtitle {{ color: {MOSS}; font-size: 3.4vh; margin-top: 2.5vh; }}
.title {{ justify-content: center; background: {PINE}; border-top-color: {KILN}; }}
.title h1 {{ color: {SAND}; font-size: 8vh; }}
.title .subtitle {{ color: {SAND}; opacity: .8; }}
ul {{ list-style: none; padding: 0; }}
li {{ font-size: 3.6vh; margin: 0 0 2.6vh 0; padding-left: 3.5vh; position: relative; }}
li::before {{ content: ""; position: absolute; left: 0; top: 1.3vh; width: 1.4vh;
  height: 1.4vh; background: {KILN}; border-radius: 50%; }}
.figure {{ flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0; }}
.figure svg {{ max-width: 100%; max-height: 100%; height: auto; }}
.footer {{ position: absolute; left: 7%; right: 7%; bottom: 3.5%; display: flex;
  justify-content: space-between; color: {MOSS}; font-size: 2.2vh; }}
.title .footer {{ color: {SAND}; opacity: .6; }}
"""

JS = """
const slides = [...document.querySelectorAll('.slide')];
let current = 0;
function show(n) {
  current = Math.max(0, Math.min(slides.length - 1, n));
  slides.forEach((s, i) => s.classList.toggle('active', i === current));
}
document.addEventListener('keydown', e => {
  if (['ArrowRight', 'PageDown', ' '].includes(e.key)) show(current + 1);
  if (['ArrowLeft', 'PageUp'].includes(e.key)) show(current - 1);
});
document.addEventListener('click', () => show(current + 1));
show(0);
"""


def parse(text):
    title, subtitle, slides = None, "", []
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("## "):
            slides.append({"title": line[3:].strip(), "items": []})
        elif line.startswith("# ") and title is None:
            title = line[2:].strip()
        elif title is not None and not slides and not subtitle:
            subtitle = line.strip()
        elif slides:
            slides[-1]["items"].append(line.strip())
    if title is None:
        sys.exit("The outline needs a '# Deck title' line.")
    if not slides:
        sys.exit("The outline needs at least one '## Slide title' line.")
    return title, subtitle, slides


def embed_svg(path, base):
    full = path if os.path.isabs(path) else os.path.join(base, path)
    try:
        with open(full, encoding="utf-8") as handle:
            svg = handle.read()
    except OSError:
        sys.exit(f"Cannot read the diagram {full}.")
    return re.sub(r"<\?xml[^>]*\?>", "", svg).strip()


def render(title, subtitle, slides, base):
    total = len(slides) + 1
    parts = [
        '<section class="slide title">',
        f"<h1>{escape(title)}</h1>",
        f'<p class="subtitle">{escape(subtitle)}</p>' if subtitle else "",
        f'<div class="footer"><span>Kiln &amp; Pine</span><span>1 / {total}</span></div>',
        "</section>",
    ]
    for n, slide in enumerate(slides, start=2):
        bullets = [i[2:].strip() for i in slide["items"] if i.startswith(("- ", "* "))]
        images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", "\n".join(slide["items"]))
        if len(bullets) > MAX_BULLETS:
            sys.exit(f"Slide '{slide['title']}' has {len(bullets)} bullets, the limit is {MAX_BULLETS}.")
        parts.append('<section class="slide">')
        parts.append(f"<h2>{escape(slide['title'])}</h2>")
        if bullets:
            parts.append("<ul>" + "".join(f"<li>{escape(b)}</li>" for b in bullets) + "</ul>")
        for image in images:
            parts.append(f'<div class="figure">{embed_svg(image, base)}</div>')
        parts.append(
            f'<div class="footer"><span>Kiln &amp; Pine</span><span>{n} / {total}</span></div>'
        )
        parts.append("</section>")
    body = "\n".join(p for p in parts if p)
    return (
        "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{escape(title)}</title>\n<style>{CSS}</style>\n</head>\n<body>\n"
        f"{body}\n<script>{JS}</script>\n</body>\n</html>\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("outline", help="Markdown outline file")
    parser.add_argument("--out", required=True, help="HTML file to write")
    args = parser.parse_args()

    with open(args.outline, encoding="utf-8") as handle:
        title, subtitle, slides = parse(handle.read())
    base = os.path.dirname(os.path.abspath(args.outline))
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(render(title, subtitle, slides, base))
    print(f"Wrote {args.out} ({len(slides) + 1} slides)")


if __name__ == "__main__":
    main()
