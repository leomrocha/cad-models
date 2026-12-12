# ASME B16.9 NPS 4 long-radius 180 degree butt-weld return

An NPS 4 long-radius 180° return with 305 mm center-to-center spacing, 210 mm back-to-face height and a 114.3 mm outside diameter at bevel. The representative uses 6.02 mm nominal wall and a single 37.5° bevel at each end.

ASME B16.9 Table 6.1-3 (semetalgroup.com ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf (page 21)) · [ASME B16.9](https://www.asme.org/codes-standards/find-codes-standards/b16-9-factory-made-wrought-buttwelding-fittings) · [ASME B16.25](https://www.asme.org/codes-standards/find-codes-standards/b16-25-buttwelding-ends)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.9-2024-long-radius-returns.json butt-weld-return --size 4 --wall-mm 6.02 --out asme-b16-9-return.ifc
```

[IFC](asme-b16-9-return.ifc) · [Isometric](asme-b16-9-return.png)
