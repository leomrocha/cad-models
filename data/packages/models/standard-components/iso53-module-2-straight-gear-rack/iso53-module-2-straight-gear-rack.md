# ISO 53 module 2 straight gear rack

A module 2 type A straight gear rack with 20 pitches, 20° pressure angle, 16 mm face width and 10 mm of backing below the roots. The rack is 125.664 mm long and 14.5 mm high. The tooth roots use the 0.76 mm basic rack radius.

[ISO 53:1998](https://www.iso.org/standard/22643.html) · [Basic rack profiles](https://law.resource.org/pub/in/bis/S01/is.2535.1.2004.pdf#page=10) · [ISO 54:1996 normal modules](https://www.iso.org/standard/22644.html)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso53-1998-iso54-1996-straight-gear-racks.json straight-gear-rack --size A --module-mm 2 --teeth 20 --face-width-mm 16 --backing-mm 10 --out iso53-module-2-straight-gear-rack.ifc
```

[IFC](iso53-module-2-straight-gear-rack.ifc) · [Isometric](iso53-module-2-straight-gear-rack.png)
