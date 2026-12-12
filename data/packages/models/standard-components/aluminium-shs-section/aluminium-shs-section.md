# Extruded aluminium shs section M1.90024

Extruded aluminium SHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Die M1.90024.

Aliplast standard profile catalogue (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 7))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/aliplast-2021-square-tubes.json aluminium-tube --size M1.90024 --length-mm 160 --out aluminium-shs-section.ifc
```

[IFC](aluminium-shs-section.ifc) · [Isometric](aluminium-shs-section.png)
