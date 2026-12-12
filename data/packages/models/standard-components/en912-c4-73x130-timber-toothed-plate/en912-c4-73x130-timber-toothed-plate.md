# EN 912 Type C4 73 × 130 single-sided oblong timber toothed plate

Type C4 oblong timber plate with a raised collar and single-sided teeth. Centre hole at X = Y = 0 mm, long axis X, underside Z = 0 mm. Size C4 73 x 130 / 20.4.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 81)) · [Source 2](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=26) · [Source 3](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=199)

The plate has eight 13.25 mm teeth and six 8 mm teeth on one face. The 4 mm high collar surrounds the standard Ø20.4 mm bore in this representative. The generator also supports Ø16.4, Ø22.4 and Ø24.4 mm centre bores. The two Ø16 mm side holes, collar and tooth geometry are modeled as a connected solid. The outline stations, sharp bends, tooth base widths and pair of side holes 30 mm from the centre are CAD selections.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c4-research.json timber-toothed-plate --size 'C4 73 x 130 / 20.4' --out en912-c4-73x130-timber-toothed-plate.ifc
```

[IFC](en912-c4-73x130-timber-toothed-plate.ifc) · [Isometric](en912-c4-73x130-timber-toothed-plate.png)
