# Hot-rolled steel IPN 180 tapered-flange beam

IPN hot-rolled steel section with nominal radii and square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Size IPN 180.

[Source 1](https://www.dinmedia.de/en/standard/din-en-10365/256887762) · Source 2 (amprojects-b5.aware.be Sections-merchant-bars-brochure.pdf (page 88))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10365-2017-ipn.json steel-open-section --size 'IPN 180' --length-mm 400 --out en10365-ipn-180-tapered-beam.ifc
```

[IFC](en10365-ipn-180-tapered-beam.ifc) · [Isometric](en10365-ipn-180-tapered-beam.png)
