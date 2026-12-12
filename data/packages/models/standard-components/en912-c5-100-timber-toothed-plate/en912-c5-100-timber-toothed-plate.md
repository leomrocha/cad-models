# EN 912 Type C5 100 double-sided square timber toothed plate

Type C5 square timber plate with alternating outer and inner teeth. Opening centred at X = Y = 0 mm, sides parallel to axes, sheet midplane Z = 0 mm. Size C5 100.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 82)) · [Source 2](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=27)

The C5 100 representative has a 40 mm square clear opening inside its toothed perimeter and a 100 mm outside envelope. The generator also supports the 130 mm plate with a 52 mm clear opening. Both sizes have 36 outer teeth and 20 inner teeth, alternating on the two faces, and four corner holes. The outline proportions, tooth widths, sharp bend geometry and corner hole sizes and positions are CAD selections.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c5-research.json timber-toothed-plate --size 'C5 100' --out en912-c5-100-timber-toothed-plate.ifc
```

[IFC](en912-c5-100-timber-toothed-plate.ifc) · [Isometric](en912-c5-100-timber-toothed-plate.png)
