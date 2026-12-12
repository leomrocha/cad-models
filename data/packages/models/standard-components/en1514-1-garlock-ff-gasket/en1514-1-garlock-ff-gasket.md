# Garlock EN 1514-1 FF DN100 PN16 gasket

A DN100 PN16 full-face gasket with Ø115 mm inside diameter, Ø220 mm outside diameter and eight Ø18 mm holes on a Ø180 mm bolt circle. The representative has a 2 mm free thickness. The diameters and bolting pattern come from the Garlock 2020 Form FF schedule.

Garlock drawing and size table (www.garlockeurope.com Garlock_Catalog_Gasketing_Gasket-Dimensions_20078_EN-EU_LR.pdf (page 7))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en1514-1-ff-flat-gaskets.json flat-gasket --size 'DN100 PN16' --thickness-mm 2.0 --out en1514-1-garlock-ff-gasket.ifc
```

[IFC](en1514-1-garlock-ff-gasket.ifc) · [Isometric](en1514-1-garlock-ff-gasket.png)
