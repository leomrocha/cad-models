# ISO 4026:2003 hexagon socket flat-point set screw

M6 × 12 flat-point set screw with chamfered ends, blind hex recess and smooth nominal thread envelope. The hex socket starts at Z = 0 mm and the flat point faces +Z. This example uses a 3.02 mm hex socket across flats, a 3.5 mm socket depth and a 4 mm flat point diameter.

[ISO 4026:2003](https://www.iso.org/standard/36431.html) · [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/36431/f53ced64ab1946679bd80f0a0e6cac63/ISO-4026-2003.pdf#page=6)

## Regenerate

The recipe lists the commercial lengths in ISO 4026:2003 Table 1. Run the generator from the repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso4026-2003.json flat-point-set-screw --size M6 --length-mm 12 --out iso4026-flat-point-set-screw.ifc
```

[IFC](iso4026-flat-point-set-screw.ifc) · [Isometric](iso4026-flat-point-set-screw.png)
