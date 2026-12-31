# Gold: notes for AI agents

Gold that has been handled for years, for Blender and Cycles, with a little copper in its colour, fine scratches and brown dirt in the hollows. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Gold.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Handled gold', 'Bright gold']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Handled gold**, **Bright gold**.
- **No UVs needed:** it uses object coordinates, in metres. Apply the scale of the object first.
- **Optional point attributes, 0 to 1:** `wear`, `cavity`, `grime`.
- **The scratches and grain are at real size,** made for things as small as coins, so keep models at real size too.

## Change it

The script is `gold/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
