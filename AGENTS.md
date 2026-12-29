# Gold: notes for AI agents

Gold that has been handled for years, for Blender and Cycles, with a little copper in its colour, fine scratches and brown dirt in the hollows. There are no models here. `README.md` explains it to people. This file covers what you need to use or change it.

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

1. Edit `source/build.py`. It makes every file here, so don't edit the `.blend` files by hand.
2. Rebuild:
   ```
   blender -b --factory-startup --python-exit-code 1 -P source/build.py
   ```
3. Test it on a model, close up and from a few metres away.

- Keep the material and attribute names the same, because other scenes use them by name.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
