# EN 912 Type C6 50 double-sided round timber toothed plate

Type C6 stamped timber plate with alternating triangular teeth on both sides. Bolt axis X = Y = 0 mm, sheet midplane Z = 0 mm, optional nail holes on X. Size C6 50 / 12.5.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 82)) · Source 2 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 83))

The C6 50 representative has a Ø12.5 mm minimum clear bore, 24 alternating exterior teeth and two nail holes. The generator provides the two bore endpoints listed for each of the four outside diameters in Table 5.10. Intermediate bore sizes remain to be confirmed from EN 912 Table C.6. Nail holes are optional. The root diameter, tooth base widths, sharp bend geometry and nail-hole diameters are CAD selections.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c6-research.json timber-toothed-plate --size 'C6 50 / 12.5' --nail-holes --out en912-c6-50-timber-toothed-plate.ifc
```

[IFC](en912-c6-50-timber-toothed-plate.ifc) · [Isometric](en912-c6-50-timber-toothed-plate.png)
