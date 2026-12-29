# Sash window

An adjustable sliding sash window for Blender, with its frame, trim and sill, in the plain style of about 1800.

![The window from indoors](images/preview.jpg)

- **It opens:** the lower sash slides up behind the upper one
- **Any size:** choose the panes and it builds the window to fit
- **Two sides:** brown wood indoors, and grey weathered wood outdoors
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/sash-window
python3 asset-format/asset_tool.py fetch sash-window
```

Then append the collection **Sash window** from the file you need:

| File | For | Faces |
|---|---|---|
| `Sash window - Hero.blend` | Close-ups | 3,561,586 |
| `Sash window - Standard.blend` | Normal shots | 136,916 |
| `Sash window - Background.blend` | Filling a scene | 2,152 |
| `Sash window.blend` | Changing its size and shape | |

Move or turn it with the empty called **Sash window**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Sash window.blend`, select the empty called **Sash window**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Panes across | In each sash |
| Rows above, Rows below | In the upper and lower sash |
| Pane width, Pane height | The size of the glass |
| Wall thickness | How deep the frame is |
| Raise | Slides the lower sash up. It stops before the top |

**In the ready-made files,** slide the empty called **Sash window, lower sash** along Z.

As built, it has 9 panes over 6 and needs an opening about 78 cm wide and 1.5 m high, behind the trim.

The design is original, based on plain American buildings of about 1800. It isn't a copy of a real one, and the sizes are estimates.

![From outdoors](images/outside.jpg)

![The sash and shelf, close up](images/close-up.jpg)

## What it's made from

| Part | Repository |
|---|---|
| Sashes | [Window sash](https://github.com/StoryUniverseStudio/window-sash) |
| Frame, trim and sill | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board), [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged) |
| Glass | [Window glass](https://github.com/StoryUniverseStudio/window-glass) |
| Putty | [Limewash](https://github.com/StoryUniverseStudio/limewash) |

## Getting the big files

`Sash window - Hero.blend` (107 MB) is attached to the [release](https://github.com/StoryUniverseStudio/sash-window/releases), and doesn't come with a clone. Either:

- **Use the tool:** put [Asset format](https://github.com/StoryUniverseStudio/asset-format) beside this folder and run `python3 asset-format/asset_tool.py fetch sash-window`. It downloads the file and checks it.
- **Or by hand:** download from the release, change the dots in the name back to spaces (`Sash window - Hero.blend`), and put it in this folder.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch sash-window --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** uses version 1.0.1 of [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged), so cut ends are no longer too yellow. The models are the same
- **1.0.0:** first version
