# EN 1514-1 SR DN100 PN16 gasket

A DN100 PN16 gasket for spigot-and-recess flanges with Ø115 mm inside diameter, Ø149 mm outside diameter and 2 mm free thickness. The diameters come from the KWO Form SR schedule.

KWO SR drawing and dimensions (www.kwo-ptfe.de 20240205_tbs_dimension_tables_flat_gaskets_din_en_1514_rev.002.pdf (page 2)) · EN 1514-1:1997 size ranges (upload.digoodcms.com file_1576070574_Flange-gasket-full-size.pdf (page 10))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en1514-1-1997-sr-flat-gaskets.json flat-gasket --size 'DN100 PN16' --thickness-mm 2.0 --out en1514-1-kwo-sr-gasket.ifc
```

[IFC](en1514-1-kwo-sr-gasket.ifc) · [Isometric](en1514-1-kwo-sr-gasket.png)
