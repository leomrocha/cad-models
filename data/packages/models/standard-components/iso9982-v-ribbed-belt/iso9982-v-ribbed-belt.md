# ISO 9982 6PK800 V-ribbed belt

An industrial PK belt with six ribs on a 3.56 mm pitch and an 800 mm effective length. This draft shows a nominal equal-pulley layout with two Ø80 mm effective diameters at 274.336 mm centres. The file contains the belt body. The rib section uses smooth tangent CAD radii and a selected 0.04 mm radial seating clearance.

[ISO 9982:2021](https://www.iso.org/standard/82249.html) · [Belt rib cross-section](https://www.normsplash.com/FreeDownload/114785584/ISO-9982-2021-en.pdf#page=14) · [Belt dimensions and measuring arrangement](https://www.normsplash.com/FreeDownload/114785584/ISO-9982-2021-en.pdf#page=15) · [Effective-length tolerances](https://www.normsplash.com/FreeDownload/114785584/ISO-9982-2021-en.pdf#page=17)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso9982-2021-v-ribbed-belts.json v-ribbed-belt --size PK --effective-length-mm 800.0 --ribs 6 --mounted-diameter-mm 80.0 --out iso9982-v-ribbed-belt.ifc
```

[IFC](iso9982-v-ribbed-belt.ifc) · [Isometric](iso9982-v-ribbed-belt.png)
