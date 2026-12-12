# Hot-rolled steel L 50x50x5 section

Angle hot-rolled steel section with nominal radii and square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Size L 50x50x5.

[Standard](https://www.dinmedia.de/en/standard/din-en-10056-1/256887676) · Equal legs (orangebook.arcelormittal.com 220) · Unequal legs (orangebook.arcelormittal.com 225) · Large angle drawing (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 98)) · [Standard dimensions](https://preview.sist.si/sist-preview/39755/0657aceb486b4229b5f56a363891638a/SIST-EN-10056-1-2017.pdf#page=8)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10056-1-2017-angle.json steel-open-section --size 'L 50x50x5' --length-mm 300 --out steel-angle-section.ifc
```

[IFC](steel-angle-section.ifc) · [Isometric](steel-angle-section.png)
