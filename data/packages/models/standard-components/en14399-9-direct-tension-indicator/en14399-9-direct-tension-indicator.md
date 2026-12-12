# EN 14399-9 M20 H10 direct tension indicator

Uncompressed M20 H10 geometry with a Ø21 mm bore, Ø43.5 mm outside diameter, 3.5 mm body thickness and six 1.2 mm high rectangular protrusions. The CAD uses selected nominal envelope dimensions and a schematic protrusion profile. The drawing and table give the geometry before installation.

[EN 14399-9:2018](https://store.uni.com/en/en-14399-9-2018) · [Figure 1](https://preview.sist.si/sist-preview/59427/2aee5f91d4a54cce80bfcee47fa400b3/SIST-EN-14399-9-2018.pdf#page=11) · [Table 2](https://preview.sist.si/sist-preview/59427/2aee5f91d4a54cce80bfcee47fa400b3/SIST-EN-14399-9-2018.pdf#page=12)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en14399-9-2018-direct-tension-indicators.json direct-tension-indicator --size M20 --property-designation H10 --protrusion-count 6 --protrusion-height-mm 1.2 --out en14399-9-direct-tension-indicator.ifc
```

[IFC](en14399-9-direct-tension-indicator.ifc) · [Isometric](en14399-9-direct-tension-indicator.png)
