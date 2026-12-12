# ISO 53 module 2 external spur gear

A module 2 external spur gear with a type A basic rack, 32 teeth, 20° pressure angle, 16 mm face width, and Ø15 mm bore. The pitch, tip and root diameters are 64, 68 and 59 mm. The involute flanks and rounded root transitions are generated from the reference rack.

[ISO 53:1998](https://www.iso.org/standard/22643.html) · [Basic rack profiles](https://law.resource.org/pub/in/bis/S01/is.2535.1.2004.pdf#page=10) · [ISO 54:1996 normal modules](https://www.iso.org/standard/22644.html)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso53-1998-iso54-1996-external-spur-gears.json spur-gear --size A --module-mm 2 --teeth 32 --face-width-mm 16 --bore-mm 15 --out iso53-module-2-spur-gear.ifc
```

[IFC](iso53-module-2-spur-gear.ifc) · [Isometric](iso53-module-2-spur-gear.png)
