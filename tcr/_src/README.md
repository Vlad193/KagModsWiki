# Territory Control: Reforged wiki sources

Rebuild after a mod update, from the repository root (`<mod>` = the mod folder, `<base>` = `<KAG>/Base`):

```powershell
python -I tcr/_src/extract.py <mod> tcr/_src
python -I tcr/_src/guns.py <mod> tcr/_src
python -I tcr/_src/make_images.py <mod> <base>
python -I tcr/_src/labs_check.py <mod>
python -I tcr/_src/make_pages.py
Remove-Item -Recurse tcr/assets/img
python -I <kag-mod-wiki skill>/scripts/build_site.py tcr/_src tcr
python -I _tools/add_home_button.py
```

- Shop tables, the engineer build menu and gun stats are read from the mod by the scripts.
- Lab reactions are written by hand in `p_labs.py`; `labs_check.py` compares their heat, pressure and products with the mod.
- Everything else (texts, furnace ratios, faction numbers, the peasant menu) is written by hand in `p_*.py` and `notes.py`: check it against the diff of a new mod version.
- Vehicles and other layered sprites are assembled from the layer list in `vehicles.py` (copied by hand from their scripts); turrets and character heads are listed in `make_images.py`.
- `make_pages.py` deletes unused pictures, so run `make_images.py` before it.
