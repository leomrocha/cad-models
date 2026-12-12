# EN 912 Type C7 50 single-sided round timber toothed plate

Type C7 single-sided toothed timber plate with a raised bolt-hole collar. Bolt axis X = Y = 0 mm, underside Z = 0 mm, optional nail holes on X. Size C7 50 / 12.5.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 82)) · Source 2 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 83))

The C7 50 representative has a Ø12.5 mm minimum clear bore, 12 teeth on one face and two optional nail holes. The collar is modeled 2.25 mm high from the plate underside, estimated as 2.5 times the sheet thickness from Figure 5.8. The generator provides the two bore endpoints listed for each of the four outside diameters in Table 5.10. Intermediate bores and the collar height remain to be confirmed from EN 912 Table C.7. The root diameter, tooth base widths, sharp bend geometry and nail-hole diameters are CAD selections.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c7-research.json timber-toothed-plate --size 'C7 50 / 12.5' --nail-holes --out en912-c7-50-timber-toothed-plate.ifc
```

[IFC](en912-c7-50-timber-toothed-plate.ifc) · [Isometric](en912-c7-50-timber-toothed-plate.png)
