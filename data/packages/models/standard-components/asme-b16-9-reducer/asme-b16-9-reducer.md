# ASME B16.9 NPS 6 x 4 concentric butt-weld reducer

An NPS 6 × 4 concentric reducer with 140 mm end-to-end length and 168.3 mm and 114.3 mm outside diameters at the bevels. The representative uses 7.11 mm and 6.02 mm nominal end wall thicknesses and a 37.5° bevel at each end. The same recipe provides eccentric alignment.

ASME B16.9 Table 6.1-11 (www.gxpipetech.com piping-solutions-asme-b16.9-2024-factory-made-wrought-buttwelding-fittings.pdf (page 34)) · [ASME B16.9](https://www.asme.org/codes-standards/find-codes-standards/b16-9-factory-made-wrought-buttwelding-fittings) · [ASME B16.25](https://www.asme.org/codes-standards/find-codes-standards/b16-25-buttwelding-ends)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.9-2024-reducers.json butt-weld-reducer --size '6 x 4' --wall-mm 7.11 --small-wall-mm 6.02 --alignment concentric --out asme-b16-9-reducer.ifc
```

[IFC](asme-b16-9-reducer.ifc) · [Isometric](asme-b16-9-reducer.png)
