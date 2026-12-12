# Hot-rolled steel HE 100 A section

HE hot-rolled steel section with nominal radii and square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Size HE 100 A.

[Standard](https://www.dinmedia.de/en/standard/din-en-10365/256887762) · HE dimensions 1 (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 52)) · HE dimensions 2 (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 54)) · HE dimensions 3 (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 56)) · HE dimensions 4 (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 58)) · Orange Book section properties (orangebook.arcelormittal.com 16)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10365-2017-he.json steel-open-section --size 'HE 100 A' --length-mm 300 --out steel-he-section.ifc
```

[IFC](steel-he-section.ifc) · [Isometric](steel-he-section.png)
