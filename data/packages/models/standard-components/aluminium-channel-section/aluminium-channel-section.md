# Extruded aluminium channel section M1.90367

U extruded aluminium nominal section with square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Die M1.90367.

Aliplast standard profile catalogue, page 8 (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 9))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/aliplast-2021-channels.json aluminium-open-section --size M1.90367 --length-mm 160 --out aluminium-channel-section.ifc
```

[IFC](aluminium-channel-section.ifc) · [Isometric](aluminium-channel-section.png)

The M1.90319 recipe uses the revised 20 mm width. Aliplast 2025 channel schedule (aliplastextrusion.pl Katalog-profili-standardowych-Extrusion.pdf (page 6))
