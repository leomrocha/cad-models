# EN 912 Type B1 128 cast aluminium timber shear plate

Type B1 cast aluminium timber shear plate with opposite hub and tapered flange. Bolt axis X = Y = 0 mm, flange tip Z = 0 mm, screw holes on X. Size B1 128.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 78)) · [Source 2](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=194) · [Source 3](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=195)

The B1 128 draft retains the 128 mm maximum diameter and 120 mm flange-tip diameter. The resulting 65.28 mm modeled outside flange radius fits those dimensions and places the maximum diameter at the shoulder. The earlier DIN draft lists an approximate radius of 60 mm. The web underside and inside flange profile are interpolated from the section drawing. The B1 160 recipe uses 5.5 mm minimum web thickness from the handbook, while the earlier DIN draft shows 4.5 mm.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-b1-research.json timber-shear-plate --size 'B1 128' --out en912-b1-128-timber-shear-plate.ifc
```

[IFC](en912-b1-128-timber-shear-plate.ifc) · [Isometric](en912-b1-128-timber-shear-plate.png)
