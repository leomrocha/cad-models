# Hot-finished steel tube EHS 200x100x8

Hot-finished steel EHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Size EHS 200x100x8.

EN 10210-2:2019 Annex A.4 nested ellipses with the major axis along X.

[Source 1](https://www.dinmedia.de/en/standard/din-en-10210-2/306846700) · Source 2 (www.botopsteelpipes.com EN-10210-2-2019.pdf (page 17)) · Source 3 (www.botopsteelpipes.com EN-10210-2-2019.pdf (page 41)) · Source 4 (www.botopsteelpipes.com EN-10210-2-2019.pdf (page 42))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10210-2-2019-ehs.json steel-tube --size 'EHS 200x100x8' --length-mm 240 --out steel-ehs-tube.ifc
```

[IFC](steel-ehs-tube.ifc) · [Isometric](steel-ehs-tube.png)

## Cold-formed elliptical hollow sections

The EN 10219-2:2019 recipe covers the listed cold-formed welded steel ellipse and wall combinations. The nested ellipses use the Annex A.4 calculation section.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10219-2-2019-ehs.json steel-tube --size 'EHS 200x100x8' --length-mm 240 --out cold-formed-ehs.ifc
```

[SS-EN 10219-2:2019](https://www.sis.se/en/produkter/metallurgy/iron-and-steel-products/steel-profiles/ss-en-10219-22019/) · Table B.4 (www.botopsteelpipes.com EN-10219-2-2019.pdf (page 41))
