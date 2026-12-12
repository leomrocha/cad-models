# Rectangular timber planed 45x145

Planed rectangular timber with square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Size planed 45x145.

Technical source 1 (www.svenskttra.se st-lathunden-2021-med-utvik.pdf (page 61)) · [Technical source 2](https://cdn.standards.iteh.ai/samples/35875/cc31ae44d22b4e2087881c59d9a67c15/SIST-EN-336-2013.pdf#page=8)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en336-2013-planed-timber.json timber-section --size 'planed 45x145' --length-mm 2400 --out timber-planed-section.ifc
```

[IFC](timber-planed-section.ifc) · [Isometric](timber-planed-section.png)
