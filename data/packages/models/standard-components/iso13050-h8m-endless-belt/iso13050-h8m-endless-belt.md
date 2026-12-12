# ISO 13050 H8M endless synchronous belt

An H8M circular synchronous belt with 80 teeth, 640 mm nominal pitch length, and 30 mm width. The belt has a 6 mm whole height, 3.38 mm tooth height, 0.76 mm root radius and 2.59 mm tip radius.

[ISO 13050:2022](https://www.iso.org/standard/82453.html) · [Profile H tooth dimensions](https://standards.theiteh.com/catalog/standards/iso/1ab35798-3583-4e07-b16b-3b18be61a4fe/iso-13050-2022) · Nominal belt widths (previewnorm.com ISO 13050-2022 PDF.pdf (page 21))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso13050-2022-profile-h-synchronous-belts.json profile-h-belt --size H8M --width-mm 30 --teeth 80 --out iso13050-h8m-endless-belt.ifc
```

[IFC](iso13050-h8m-endless-belt.ifc) · [Isometric](iso13050-h8m-endless-belt.png)
