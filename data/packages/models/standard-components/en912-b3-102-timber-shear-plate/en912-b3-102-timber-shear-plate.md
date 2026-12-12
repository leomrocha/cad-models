# EN 912 Type B3 102 cast timber shear plate

Type B3 cast timber shear plate with a same-face hub and flange, four apertures and two nail slots. Bolt axis X = Y = 0 mm, flat underside Z = 0 mm, nail slots on X. Size B3 102.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 77)) · Source 2 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 78))

Figure 5.3 depicts the same-face hub and flange, four lightening apertures and two nail slots. The hub, aperture and slot dimensions are CAD estimates. The model uses a 0.5 mm web land between the apertures and the inner flange wall. The outside diameter, height, bolt hole and web and flange thicknesses come from Table 5.4.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-b3-research.json timber-shear-plate --size 'B3 102' --out en912-b3-102-timber-shear-plate.ifc
```

[IFC](en912-b3-102-timber-shear-plate.ifc) · [Isometric](en912-b3-102-timber-shear-plate.png)
