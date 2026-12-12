# ISO 13050 G8M endless synchronous belt

A circular G8M synchronous belt with 80 teeth, 640 mm nominal pitch length, and 36 mm width. The 5.87 mm belt section has 3.43 mm high teeth and a 1.378 mm tip chord. The flanks use the ISO 13050 profile G equation and the roots use the 0.74 mm rounded transition.

[ISO 13050:2022](https://www.iso.org/standard/82453.html) · [Profile G tooth equation](https://cdn.standards.iteh.ai/samples/82453/0e1d2bcffa7845508a40c1398697a52b/ISO-13050-2022.pdf#page=10) · [Nominal belt widths](https://cdn.standards.iteh.ai/samples/82453/0e1d2bcffa7845508a40c1398697a52b/ISO-13050-2022.pdf#page=11)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso13050-2022-profile-g-synchronous-belts.json profile-g-belt --size G8M --width-mm 36 --teeth 80 --out iso13050-g8m-endless-belt.ifc
```

[IFC](iso13050-g8m-endless-belt.ifc) · [Isometric](iso13050-g8m-endless-belt.png)
