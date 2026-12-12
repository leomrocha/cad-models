# ISO 17396 AT5 open-ended synchronous belt

An AT5 open-ended synchronous belt cut, 30 mm long and 16 mm wide. The staggered double-sided section is 3.05 mm high with six 5 mm pitches. Each tooth has 50° included flanks, 1.20 mm tooth height, a 0.4 mm head radius and a 0.6 mm root radius. The CAD represents the belt outline and its cut faces.

[ISO 17396:2024](https://www.iso.org/standard/88593.html) · [AT tooth profile](https://cdn.standards.iteh.ai/samples/88593/f5dfe5f2a1864ef58b4556eed767b4ab/ISO-17396-2024.pdf#page=10) · [Nominal belt widths](https://cdn.standards.iteh.ai/samples/88593/f5dfe5f2a1864ef58b4556eed767b4ab/ISO-17396-2024.pdf#page=10)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso17396-2024-open-timing-belts.json open-timing-belt --size AT5 --width-mm 16 --teeth 6 --layout double-staggered --out iso17396-at5-open-timing-belt.ifc
```

[IFC](iso17396-at5-open-timing-belt.ifc) · [Isometric](iso17396-at5-open-timing-belt.png)
