# Slide Outlines

The outline is plain Markdown. `scripts/slide_deck.py` reads exactly this:

```markdown
# Deck title
Optional subtitle on the second line

## First slide title
- A bullet
- Another bullet

## Second slide title
![](order-process.svg)
```

Rules:

- Five slides unless the user asks for another number, title slide not counted
- At most four bullets per slide, at most eight words per bullet
- Slide titles say the point of the slide ("Payment is checked before picking"),
  not the topic ("Payment")
- The last slide is "What happens next" with one to three bullets
- No speaker notes in the outline
