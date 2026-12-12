# EN 912 Type B4 140 grey cast iron timber shear plate

Type B4 grey cast iron timber shear plate with a curved peripheral flange. Bolt axis X = Y = 0 mm, flange tip Z = 0 mm, widest diameter at web midplane. Size B4 140.

Source 1 (lignumdata.s3.eu-west-1.amazonaws.com 1378393658final776.pdf (page 1)) · Source 2 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 78))

The B4 140 draft has a Ø71 mm bore. The generator also accepts the documented Ø21 mm bores for the Ø140 and Ø160 plates. Lignum Figure 2 identifies the opposing curved flange surfaces and their center plane. The model uses a common radius of 0.55 times the outside diameter, estimated from the schematic. The radius is 77 mm for this representative. The values in EN 912 Table B.4 remain to be verified.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-b4-research.json timber-shear-plate --size 'B4 140' --out en912-b4-140-timber-shear-plate.ifc
```

[IFC](en912-b4-140-timber-shear-plate.ifc) · [Isometric](en912-b4-140-timber-shear-plate.png)
