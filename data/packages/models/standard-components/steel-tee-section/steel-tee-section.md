# Hot-rolled steel T 50 section

Tee hot-rolled steel section with nominal radii and square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Size T 50.

[Standard](https://www.dinmedia.de/en/standard/din-en-10055/2689665) · Dimensioned drawing (eurometals-steel.de EUROMETALS-Catalogue.pdf (page 19))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10055-1995-tee.json steel-open-section --size 'T 50' --length-mm 300 --out steel-tee-section.ifc
```

[IFC](steel-tee-section.ifc) · [Isometric](steel-tee-section.png)
