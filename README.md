# Chat, Cowork, Code: Workshop Material

Example material for the Infralovers half-day workshop
"Chat, Cowork, Code: Diagrams, Slides and Videos with Claude".

Kiln & Pine is a made-up online shop for outdoor cookware. Everything here
uses it as the example, so you never need real company data.

## What is in here

| Path | What it is |
|---|---|
| `skills/kiln-pine-visuals/` | A skill that makes diagrams, slide decks and storyboards look the same every time |
| `.claude-plugin/` | Makes this repo a plugin and its own plugin marketplace |
| `examples/order-process.md` | A short wiki page about the order process, the input for the exercises |
| `examples/storyboard.md` | A 30-second storyboard about the same process |
| `examples/launch-brief.md` | A launch brief for a new product, for your own slides or storyboard when you have no file at hand |
| `examples/animatic-studio.html` | A reference Claude app: plays a storyboard as an animatic, writes new ones with Claude, installs as a desktop app |

## Install the skill in Claude Desktop

You need Claude Pro or higher and Claude Desktop.

1. Open **Customize**, then **Plugins**
2. Choose **Add**, then **Add marketplace**
3. Enter `infralovers-academy/training-claude-workshop`
4. Install **kiln-pine-visuals**

The plugin stays on your account after the workshop. Updates arrive with
**Check for updates** in the same place.

No GitHub access? Download this repo as a ZIP and use **Add**, then
**Upload plugin**. You get no updates that way.

## Try it

Put `examples/order-process.md` into a folder, give Claude access to the
folder, and ask:

```text
Use the Kiln & Pine visuals skill. Draw the order process from
order-process.md as a diagram and save it in this folder.
```

## Use the scripts directly

Both scripts need only Python 3:

```shell
python3 skills/kiln-pine-visuals/scripts/flow_diagram.py \
  --title "How an order reaches the warehouse" --out order-process.svg \
  "Order placed" "Payment checked" "Picking" "Packing" "Shipped"
python3 skills/kiln-pine-visuals/scripts/slide_deck.py outline.md --out deck.html
```

## A word on trust

A skill is instructions plus files that Claude follows and runs. Read a skill
before you install it, this one included, and never put passwords or API keys
into one.

## License

MIT, see [LICENSE](LICENSE). Take it apart and build your own.
