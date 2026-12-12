# ASME B16.9 NPS 4 straight butt-weld cross

An NPS 4 straight equal cross with 105 mm center-to-end distance at each of its four ports. The outside diameter at the bevel is 114.3 mm. The representative uses 6.02 mm nominal wall and a single 37.5° bevel at each end.

ASME B16.9 Table 6.1-7 (semetalgroup.com ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf (page 24)) · [ASME B16.9](https://www.asme.org/codes-standards/find-codes-standards/b16-9-factory-made-wrought-buttwelding-fittings) · [ASME B16.25](https://www.asme.org/codes-standards/find-codes-standards/b16-25-buttwelding-ends)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.9-2024-straight-crosses.json butt-weld-cross --size 4 --wall-mm 6.02 --out asme-b16-9-straight-cross.ifc
```

[IFC](asme-b16-9-straight-cross.ifc) · [Isometric](asme-b16-9-straight-cross.png)
