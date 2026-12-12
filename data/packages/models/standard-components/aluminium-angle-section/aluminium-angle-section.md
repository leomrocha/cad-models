# Extruded aluminium angle section M1.90019

L extruded aluminium nominal section with square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Die M1.90019.

Aliplast standard profile catalogue, page 3 (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 4)) · Aliplast standard profile catalogue, page 4 (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 5))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/aliplast-2021-angles.json aluminium-open-section --size M1.90019 --length-mm 160 --out aluminium-angle-section.ifc
```

[IFC](aluminium-angle-section.ifc) · [Isometric](aluminium-angle-section.png)
