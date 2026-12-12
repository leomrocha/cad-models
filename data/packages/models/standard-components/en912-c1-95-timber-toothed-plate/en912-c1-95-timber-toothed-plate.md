# EN 912 Type C1 95 double-sided timber toothed plate

Type C1 stamped timber plate with alternating triangular teeth on both sides. Bolt axis X = Y = 0 mm, sheet midplane Z = 0 mm, optional nail holes on X. Size C1 95.

[Source 1](https://gredos.usal.es/bitstream/10366/128848/1/DIM_Dom%C3%ADnguezLorenzoM_Estructurasmadera.pdf#page=134) · [Source 2](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=196)

The C1 95 representative has 24 outer teeth and 12 inner teeth, split equally between the two sheet faces. It has a Ø33 mm minimum clear bore defined by a polygon tangent to that diameter. The generator supports all seven documented sizes and the optional pair of nail holes. The tooth base widths, outer root diameter, sharp sheet bends and nail-hole dimensions are CAD selections.

The Ø140 and Ø165 alternatives use 2 mm sheet thickness per the [DIN EN 912:2011 edition notes](https://www.dinmedia.de/en/standard/din-en-912/143104385).

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c1-research.json timber-toothed-plate --size 'C1 95' --nail-holes --out en912-c1-95-timber-toothed-plate.ifc
```

[IFC](en912-c1-95-timber-toothed-plate.ifc) · [Isometric](en912-c1-95-timber-toothed-plate.png)
