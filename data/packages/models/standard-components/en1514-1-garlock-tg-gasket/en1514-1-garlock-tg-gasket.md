# Garlock EN 1514-1 TG DN100 PN16 gasket

A DN100 PN16 gasket for tongue-and-groove flanges with Ø129 mm inside diameter, Ø149 mm outside diameter and 2 mm free thickness. The diameters come from the Garlock Form TG schedule.

Garlock TG drawing and dimensions (www.garlockeurope.com Garlock_Catalog_Gasketing_Gasket-Dimensions_20078_EN-EU_LR.pdf (page 23)) · EN 1514-1:1997 size ranges (upload.digoodcms.com file_1576070574_Flange-gasket-full-size.pdf (page 10))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en1514-1-1997-tg-flat-gaskets.json flat-gasket --size 'DN100 PN16' --thickness-mm 2.0 --out en1514-1-garlock-tg-gasket.ifc
```

[IFC](en1514-1-garlock-tg-gasket.ifc) · [Isometric](en1514-1-garlock-tg-gasket.png)
