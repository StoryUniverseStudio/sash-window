# Sash window: notes for AI agents

An adjustable sliding sash window for Blender, with its frame, trim and sill, in the plain style of about 1800. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Sash window.json` | The recipe: every setting, part and position. **This is the master** |
| `Sash window.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Sash window`. Its empty has the same name, and every piece is its child.
- **Origin:** the middle of the sill, in the middle of the wall's thickness. X runs across and Z is up.
- **Outdoors is +Y,** and the room is -Y.
- **To open it,** use `Raise`. In a ready-made version, move `Sash window, lower sash` along Z, from 0.001 to 0.768. Nothing stops it going further.
- **Objects:** `Sash window, <piece>`. For example, `Sash window, upper sash` and `Sash window, sill`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The opening's size isn't a control.** The recipe works it out from the panes.
- **There's a gap of about 1.5 mm** under the closed sash, as real ones have.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Sash window.json`, then follow the shared guide. Try the settings at both ends of their ranges, and look for gaps and collisions.
