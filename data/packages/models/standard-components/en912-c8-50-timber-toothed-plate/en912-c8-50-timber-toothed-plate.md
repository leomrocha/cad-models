# EN 912 Type C8 50 double-sided square timber toothed plate

Type C8 square double-sided toothed timber plate. Bolt axis X = Y = 0 mm, sheet midplane Z = 0 mm, optional nail holes on X. Size C8 50 / 12.5.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 82)) · Source 2 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 83))

The C8 50 representative uses the mixed outline in Figure 5.9, with six inclined and two parallel tooth folds per edge. Select the parallel layout to generate a square web with all fold lines parallel to their supporting edges. That outline is a CAD interpretation of the parallel fold-line option. The generator provides both bore endpoints from Table 5.11 and optional nail holes. Intermediate bores remain to be confirmed from EN 912 Table C.8. The fold inset, tooth base widths, sharp bend geometry and nail-hole dimensions are CAD selections.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c8-research.json timber-toothed-plate --size 'C8 50 / 12.5' --nail-holes --tooth-layout mixed --out en912-c8-50-timber-toothed-plate.ifc
```

[IFC](en912-c8-50-timber-toothed-plate.ifc) · [Isometric](en912-c8-50-timber-toothed-plate.png)
