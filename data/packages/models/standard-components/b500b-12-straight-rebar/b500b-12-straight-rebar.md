# Straight B500B Ø12 reinforcing bar representative

Straight reinforcing bar with selected continuous slanted CAD ribs. Bar axis along +Z, square cut at Z = 0 mm. Size B500B 12.

[Technical source 1](https://www.normsplash.com/Samples/BSI/114736252/BS-4449-2005-A3-2016-en.pdf) · Technical source 2 (www.cebitas.com.tr BS-4449-B500B-2.pdf) · [Technical source 3](https://knowledge.bsigroup.com/products/steel-for-the-reinforcement-of-concrete-weldable-reinforcing-steel-bar-coil-and-decoiled-product-specification)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/bs4449-2016-reinforcing-bars.json rebar --size '12' --length-mm 160 --ribs --out b500b-12-straight-rebar.ifc
```

[IFC](b500b-12-straight-rebar.ifc) · [Isometric](b500b-12-straight-rebar.png)
