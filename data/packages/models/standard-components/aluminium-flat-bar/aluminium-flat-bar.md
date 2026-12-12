# Extruded aluminium flat bar M1.90152

Rectangular extruded aluminium bar with square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Die M1.90152.

Aliplast nominal die schedule (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 11)) · [Dimensional tolerance reference](https://www.dinmedia.de/en/standard/din-en-755-5/102909580)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/aliplast-2021-flat-bars.json aluminium-bar --size M1.90152 --length-mm 160 --out aluminium-flat-bar.ifc
```

[IFC](aluminium-flat-bar.ifc) · [Isometric](aluminium-flat-bar.png)
