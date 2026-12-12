# Extruded aluminium tee section M1.90126

T extruded aluminium nominal section with square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Die M1.90126.

Aliplast standard profile catalogue, page 9 (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 10))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/aliplast-2021-tees.json aluminium-open-section --size M1.90126 --length-mm 160 --out aluminium-tee-section.ifc
```

[IFC](aluminium-tee-section.ifc) · [Isometric](aluminium-tee-section.png)
