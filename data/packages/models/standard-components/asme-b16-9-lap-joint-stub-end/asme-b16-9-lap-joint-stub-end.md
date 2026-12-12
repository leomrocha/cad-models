# ASME B16.9 NPS 4 short-pattern lap joint stub end

An NPS 4 short-pattern lap joint stub end with a 76 mm overall length, Ø157 mm lap and 11 mm shoulder fillet. The selected 6.02 mm pipe wall sets the lap thickness and the bore. The open barrel end has a 37.5° preparation.

Dimensions follow Tables 6.1-9 and 11.2-1 of [ASME B16.9:2024](https://www.asme.org/codes-standards/find-codes-standards/b16-9-factory-made-wrought-buttwelding-fittings).

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.9-2024-lap-joint-stub-ends.json lap-joint-stub-end --size 4 --pattern short --wall-mm 6.02 --out asme-b16-9-lap-joint-stub-end.ifc
```

[IFC](asme-b16-9-lap-joint-stub-end.ifc) · [Isometric](asme-b16-9-lap-joint-stub-end.png)
