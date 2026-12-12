# ISO 3601-1 Class B 125B O-ring

General industrial size 125B with a Ø32.99 mm inside diameter, Ø2.62 mm circular section and Ø38.23 mm outside diameter in the free state. The dimensional receipt records the Class B inside and cross-section diameter tolerances. The model represents the nominal ring before fitting.

[ISO 3601-1:2012](https://www.iso.org/standard/58043.html) · Class B dimensional table (www.trelleborg.com o_ring_gb_en.pdf (page 81))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso3601-1-2012-class-b-o-rings.json o-ring --size 125B --out iso3601-1-class-b-o-ring.ifc
```

Use the Class A recipe with `--size 125A` for the same nominal CAD dimensions and the Class A tolerance fields. Class A dimensional table (www.trelleborg.com o_ring_gb_en.pdf (page 90))

Use the aerospace recipe with a table code such as `--size B0250` for the different nominal cross-sections in ISO 3601-1 Tables 7–11.

[IFC](iso3601-1-class-b-o-ring.ifc) · [Isometric](iso3601-1-class-b-o-ring.png)
