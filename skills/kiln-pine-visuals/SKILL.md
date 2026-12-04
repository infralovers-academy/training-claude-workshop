---
name: kiln-pine-visuals
description: Diagrams, slide decks and video storyboards in the Kiln & Pine house style. Use for any Kiln & Pine visual, process diagram, deck or storyboard.
metadata:
  version: "1.1.0"
  example: "Kiln & Pine is a made-up shop for the Infralovers workshop Chat, Cowork, Code"
---

# Kiln & Pine Visuals

Kiln & Pine is a small online shop for outdoor cookware. This skill makes sure
that every diagram, slide deck and storyboard looks and reads the same, no
matter who asks and in which chat.

Kiln & Pine is made up. It exists to show how a skill keeps visual work
consistent.

## What to produce

| Request | Output | How |
|---|---|---|
| A process, a flow, steps in order | One SVG file | Run `scripts/flow_diagram.py`. Never draw the SVG by hand |
| A slide deck, a presentation | One self-contained HTML file | Write the outline as Markdown, then run `scripts/slide_deck.py` |
| A video storyboard | A Markdown table in a `.md` file | Follow `references/storyboards.md` |

Save every result as a file in the folder the user is working in, and tell the
user the file name. If no folder is available (plain chat), show the result
and say which file name it should get.

## Diagrams

1. Pull the steps out of the user's text or file. Three to seven steps; merge
   or drop steps until it fits. Each step is two to four words, starting with a
   noun or a verb ("Payment checked", "Pick items")
2. Run the script with a short title and the source file:

   ```shell
   python3 "${CLAUDE_SKILL_DIR}/scripts/flow_diagram.py" \
     --title "How an order reaches the warehouse" \
     --source order-process.md \
     --out order-process.svg \
     "Order placed" "Payment checked" "Picking" "Packing" "Shipped"
   ```

3. Every diagram shows "Source: <file name>" in small Moss text at the bottom
   left. The script draws it: pass the file the steps came from as
   `--source`. If the steps came from chat text and not a file, leave
   `--source` out and the script uses the diagram's own file name
4. If `${CLAUDE_SKILL_DIR}` is empty, use the folder this file lives in
5. Do not edit the SVG afterwards. If something should look different, the
   script is the place to change it

## Slide decks

1. Write the outline as Markdown, following `references/slides.md`:
   one `# ` line for the deck title, one `## ` line per slide, at most four
   bullets per slide
2. Render it:

   ```shell
   python3 "${CLAUDE_SKILL_DIR}/scripts/slide_deck.py" outline.md --out deck.html
   ```

3. A diagram can go on a slide with a line `![](order-process.svg)`. The
   script embeds the SVG, so the HTML file stays a single file

## Storyboards

Follow `references/storyboards.md`: fixed columns, 30 seconds unless the user
says otherwise, the last shot is always the logo card.

## House style

Colours, type and wording are in `references/brand.md`. The scripts already
apply the colours. When writing text, follow the wording rules there.
