# Hot-rolled steel UPE 100 section

UPE hot-rolled steel section with nominal radii and square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Size UPE 100.

[Standard](https://www.dinmedia.de/en/standard/din-en-10365/256887762) · Dimensioned drawing (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 92)) · Orange Book section properties (orangebook.arcelormittal.com 253)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10365-2017-upe.json steel-open-section --size 'UPE 100' --length-mm 300 --out steel-upe-section.ifc
```

[IFC](steel-upe-section.ifc) · [Isometric](steel-upe-section.png)
