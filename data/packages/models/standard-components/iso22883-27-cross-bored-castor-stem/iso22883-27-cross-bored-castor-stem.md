# ISO 22883 Ø27 cross-bored castor stem

A Ø27 mm solid stem for a Ø200 mm castor wheel. The 45 mm stem extends above a selected Ø52 × 6 mm collar. The Ø8 mm plain fixing hole passes through the stem on an axis 19 mm above the collar.

[ISO 22883:2004](https://www.iso.org/standard/36542.html) · [Solid stem dimensions](https://cdn.standards.iteh.ai/samples/36542/0ef5dd7fcd47480e9c03fc04123f88ab/ISO-22883-2004.pdf#page=9) · [Cross-hole forms](https://cdn.standards.iteh.ai/samples/36542/0ef5dd7fcd47480e9c03fc04123f88ab/ISO-22883-2004.pdf#page=10)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso22883-2004-solid-castor-stems.json castor-solid-stem --size 200 --stem-mm 27 --length-mm 45 --collar-mm 52 6 --cross-hole plain --out iso22883-27-cross-bored-castor-stem.ifc
```

[IFC](iso22883-27-cross-bored-castor-stem.ifc) · [Isometric](iso22883-27-cross-bored-castor-stem.png)
