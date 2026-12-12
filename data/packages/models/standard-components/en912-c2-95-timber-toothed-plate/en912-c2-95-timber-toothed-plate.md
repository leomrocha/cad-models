# EN 912 Type C2 95 single-sided timber toothed plate

Type C2 single-sided toothed timber plate with a raised bolt-hole collar. Bolt axis X = Y = 0 mm, underside Z = 0 mm, nail holes on X. Size C2 95 / 20.4.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 80)) · [Source 2](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=23)

The C2 95 representative has a Ø20.4 mm minimum clear bore, a collar 4 mm high from the plate underside, 12 exterior teeth and six interior teeth on a Ø49 mm bend circle. The inner tooth height, sharp bends, punch lengths, tooth bases, perimeter roots and nail-hole dimensions are CAD selections. The generator supports five outside diameters and all 20 documented diameter and bore combinations.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c2-research.json timber-toothed-plate --size 'C2 95 / 20.4' --out en912-c2-95-timber-toothed-plate.ifc
```

[IFC](en912-c2-95-timber-toothed-plate.ifc) · [Isometric](en912-c2-95-timber-toothed-plate.png)
