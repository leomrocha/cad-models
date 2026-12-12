# Hot-finished steel tube CHS 48.3x3.2

Hot-finished CHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Size CHS 48.3x3.2.

[DIN EN 10210-2:2019-07](https://www.dinmedia.de/en/standard/din-en-10210-2/306846700) · Annex B section table (www.botopsteelpipes.com EN-10210-2-2019.pdf (page 19)) · Annex B continuation (www.botopsteelpipes.com EN-10210-2-2019.pdf (page 25))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10210-2-2019-chs.json steel-tube --size 'CHS 48.3x3.2' --length-mm 240 --out steel-chs-tube.ifc
```

[IFC](steel-chs-tube.ifc) · [Isometric](steel-chs-tube.png)

## Cold-formed circular hollow sections

The EN 10219-2:2019 recipe covers the cold-formed welded steel range. The IFC represents the nominal section with a smooth bore.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10219-2-2019-chs.json steel-tube --size 'CHS 48.3x4' --length-mm 240 --out cold-formed-chs.ifc
```

[SS-EN 10219-2:2019](https://www.sis.se/en/produkter/metallurgy/iron-and-steel-products/steel-profiles/ss-en-10219-22019/) · Table B.1 (www.botopsteelpipes.com EN-10219-2-2019.pdf (page 19))
