# ISO 19347 L-section endless synchronous belt

An L-section synchronous belt with 80 teeth, 762 mm nominal pitch length, and 19.1 mm width. The 9.525 mm pitch section has a 3.60 mm whole height, 1.91 mm tooth height, 40° included tooth angle, and 0.51 mm root and tip radii.

[ISO 19347:2015](https://www.iso.org/standard/64662.html) · [Trapezoidal tooth dimensions](https://cdn.standards.iteh.ai/samples/64662/2679d49687824e3ba99ccc3e37f9e355/ISO-19347-2015.pdf#page=8) · [Nominal belt widths](https://cdn.standards.iteh.ai/samples/64662/2679d49687824e3ba99ccc3e37f9e355/ISO-19347-2015.pdf#page=12)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso19347-2015-trapezoidal-synchronous-belts.json imperial-timing-belt --size L --width-mm 19.1 --teeth 80 --out iso19347-l-endless-belt.ifc
```

[IFC](iso19347-l-endless-belt.ifc) · [Isometric](iso19347-l-endless-belt.png)
