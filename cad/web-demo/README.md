# How the web demo is made, and how to swap its models

Page: kfost.com/th01-demo. Source: repository kfost-source/kfost-source.github.io, folder th01-demo, branch main. A push to main publishes it in about a minute. State on 2026-12-29: the house is the older draft with stand-in handles, hinges and fixings; the concept truck was added.

## Files the page loads (th01-demo/data)
- model.bin.gz: house, panes, two doors, plants, ground heights, tree places, walking grid.
- truck.bin.gz: truck and mount, with their light baked in.
- light.webp: baked light of the house. ground-near.webp: baked light on the ground, with the shadows of house and truck. Names ending in -s are the small copies for phones.
- main.js holds the views (HOME, ROOMS), Walk mode, doors, glass and light. index.html holds the fixed concept line about the truck.

## Axes
Meters. x from the hitch ball to the rear, y across, z up, road at 0. The hitch ball is at x 0, y 0, z 1.085. Demo = floor plan (mm) + (2437, -1073, +845). In three.js: (x, z, -y).

## Scripts (in this folder)
Run them in a work folder of your own that holds a copy of the page's repository as `site/` and the truck's file as `truck.glb`. `site_dec.mjs` is the page's own copy of the meshoptimizer 0.18 decoder (MIT license); copy it from the page's repository beside `enc.mjs`. Needs Python with numpy, scipy, Pillow, trimesh, embreex; Node with meshoptimizer (in nm/node_modules) and Playwright.
1. dec.mjs opens the ORIGINAL house model into raw/. Take that model from site commit e9428b5; the present file already holds the stand-ins.
2. build.py adds stand-ins and plants, writes new/. The list with positions: stand-ins.json.
3. bake_truck.py reads the truck's glTF, bakes sun, sky, bounce and shadow, writes truck/ and the two ground pictures. About 20 seconds. Copy truck/ground-near*.webp to data/.
4. nav.py makes the walking grid from house and truck. enc.mjs OUT writes model.bin.gz, enc_truck.mjs OUT writes truck.bin.gz. Vertex data has to be in meshopt format 0, the page reads only that.
5. Tests against a local server on port 8123: walk.js (walk through the house), walk_truck.js (round the truck, d or m), modes.js (every button, d or m), shot.js (pictures from a list of views), float.py (parts hanging in the air).

## New truck
Source: th01-tiny-house, cad/truck/web/th01-truck-concept.glb (large-file storage; used here: commit 26cd34cf). Run steps 3 and 4. Its origin is the house origin, so it needs no shift. The script adds plain dark inner walls to the wheel wells and behind the rims, which the light file leaves out. The published file carries a notice without the maker's name; the owner decided on 2026-12-29: "You can leave the name off."

## New house (CAD draft 13 or later)
This is the larger job, because the light on the house is baked for the present shape.
- Bring the model into the page's form: 28 bytes a point (place, direction, light-map place, paint, kind, calm); see build.py and houseMaterial in main.js. With calm's last byte at 255 a point carries its own light, as the truck does. The same bake as in bake_truck.py can therefore light a new house without a light map.
- Keep doors as separate parts door1, door2, glass2 and check their hinge places in main.js.
- Drop the stand-ins the new drawing replaces, make the ground shadow new, then run steps 3 to 5.
- [drawing-faults.md](drawing-faults.md) lists what the page showed to be wrong in house draft 12; look at the new draft with it.

The scripts ran in the thread that made the page. Here they are kept as they were, with neutral paths; a run from this folder is still to come.
