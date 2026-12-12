# ASME B16.9 NPS 4 90 degree long-radius butt-weld elbow

An NPS 4 long-radius 90° elbow with 152 mm center-to-end distance and a 114.3 mm outside diameter at bevel. The representative uses 6.02 mm nominal wall and the single 37.5° bevel with a 1.6 mm root face.

ASME B16.9 Table 6.1-1 (semetalgroup.com ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf (page 19)) · [ASME B16.9](https://www.asme.org/codes-standards/find-codes-standards/b16-9-factory-made-wrought-buttwelding-fittings) · [ASME B16.25](https://www.asme.org/codes-standards/find-codes-standards/b16-25-buttwelding-ends)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.9-2024-long-radius-elbows.json butt-weld-elbow --size 4 --angle-deg 90 --wall-mm 6.02 --out asme-b16.9-long-radius-elbow.ifc
```

[IFC](asme-b16.9-long-radius-elbow.ifc) · [Isometric](asme-b16.9-long-radius-elbow.png)
