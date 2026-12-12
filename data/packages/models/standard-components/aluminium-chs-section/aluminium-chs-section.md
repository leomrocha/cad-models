# Extruded aluminium chs section M1.90242

Extruded aluminium CHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Die M1.90242.

Aliplast standard profile catalogue (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 6))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/aliplast-2021-round-tubes.json aluminium-tube --size M1.90242 --length-mm 160 --out aluminium-chs-section.ifc
```

[IFC](aluminium-chs-section.ifc) · [Isometric](aluminium-chs-section.png)
