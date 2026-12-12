# Hot-rolled steel IPE 100 section

IPE hot-rolled steel section with nominal radii and square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Size IPE 100.

[Standard](https://www.dinmedia.de/en/standard/din-en-10365/256887762) · Large sizes (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 46)) · Medium sizes (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 48)) · Small sizes (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 50)) · Orange Book section properties (orangebook.arcelormittal.com 232)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10365-2017-ipe.json steel-open-section --size 'IPE 100' --length-mm 300 --out steel-ipe-section.ifc
```

[IFC](steel-ipe-section.ifc) · [Isometric](steel-ipe-section.png)
