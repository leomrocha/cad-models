# ISO 22883 R44 castor top plate

An ISO 22883 R44 top plate with a 175 × 140 mm outer envelope and four Ø13.5 mm medium-clearance holes for M12 fixing bolts on a 140 × 105 mm pattern. This representative uses an 8 mm plate with 4 mm corners for a 200 mm wheel.

[ISO 22883:2004](https://www.iso.org/standard/36542.html) · [Rectangular top plate dimensions](https://cdn.standards.iteh.ai/samples/36542/0ef5dd7fcd47480e9c03fc04123f88ab/ISO-22883-2004.pdf#page=8) · [ISO 273:1979 clearances](https://www.iso.org/standard/4183.html)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso22883-2004-castor-top-plates.json castor-top-plate --size R44 --thickness-mm 8 --bolt-mm 12 --wheel-mm 200 --corner-radius-mm 4 --out iso22883-r44-castor-top-plate.ifc
```

[IFC](iso22883-r44-castor-top-plate.ifc) · [Isometric](iso22883-r44-castor-top-plate.png)
