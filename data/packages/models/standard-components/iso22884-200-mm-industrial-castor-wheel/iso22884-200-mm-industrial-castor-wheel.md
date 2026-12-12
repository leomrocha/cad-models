# ISO 22884 Ø200 industrial castor wheel

A Ø200 mm castor wheel with a 75 mm hub and Ø25 mm axle bore. The model uses a separate 60 mm wide tread band with 4 mm shoulders. The hub width and axle combination follow ISO 22884 Table 4.

[ISO 22884:2004](https://www.iso.org/standard/36543.html) · [Wheel fitting dimensions](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=8)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso22884-2004-industrial-castor-wheels.json industrial-castor-wheel --size 200 --hub-width-mm 75 --axle-mm 25 --out iso22884-200-mm-industrial-castor-wheel.ifc
```

[IFC](iso22884-200-mm-industrial-castor-wheel.ifc) · [Isometric](iso22884-200-mm-industrial-castor-wheel.png)
