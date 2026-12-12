# EN 912 Type C9 50 single-sided square timber toothed plate

Type C9 square single-sided toothed timber plate with a raised collar. Bolt axis X = Y = 0 mm, underside Z = 0 mm, optional nail holes on X. Size C9 50 / 12.5.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 83))

The C9 50 representative uses the outline in Figure 5.9, with four 60° fold lines per edge and all 16 teeth on one face. The collar is modeled 3 mm high from the plate underside, estimated at 2.5 times the sheet thickness. The generator provides both bore endpoints from Table 5.11 and optional nail holes. Intermediate bores and the collar height remain to be confirmed from EN 912 Table C.9. The fold inset, tooth base widths, sharp bend geometry and nail-hole dimensions are CAD selections.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c9-research.json timber-toothed-plate --size 'C9 50 / 12.5' --nail-holes --out en912-c9-50-timber-toothed-plate.ifc
```

[IFC](en912-c9-50-timber-toothed-plate.ifc) · [Isometric](en912-c9-50-timber-toothed-plate.png)
