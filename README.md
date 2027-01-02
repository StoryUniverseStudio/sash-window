# Sash window

An adjustable sliding sash window for Blender, with its frame, trim and sill, in the plain style of about 1800.

![The window from indoors](images/preview.jpg)

- **It opens:** the lower sash slides up behind the upper one
- **Any size:** choose the panes and it builds the window to fit
- **Two sides:** brown wood indoors, and grey weathered wood outdoors
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/sash-window
python3 asset-format/asset_tool.py fetch sash-window
```

Then link or append the **Sash window** collection from `Sash window.blend`. It has no scripts inside.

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
| Weather on the outside of the frame | [Weather side](https://github.com/StoryUniverseStudio/weather-side) |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Sash window.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch sash-window --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "sash-window/Sash window.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Sash window:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 3,561,586 |
| Standard | Normal shots | 136,916 |
| Background | Filling a scene | 2,152 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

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

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.2:** now lists Limewash 1.0.2 and Aged pine 1.0.3. It looks and works the same as before
- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Sash window.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.1. It looks and works the same
- **1.0.1:** uses version 1.0.1 of [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged), so cut ends are no longer too yellow. The models are the same
- **1.0.0:** first version
