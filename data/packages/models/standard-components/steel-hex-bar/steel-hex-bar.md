# Hot-rolled hex steel bar 19 AF

Hexagonal hot-rolled steel bar with nominal section and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Size 19 AF.

[BS EN 10061:2003](https://knowledge.bsigroup.com/products/hot-rolled-hexagon-steel-bars-for-general-purposes-dimensions-and-tolerances-on-shape-and-dimensions) · Preferred dimensions and mass (www.scribd.com EN-10061-2003-Extracto-Tolerancias-Hexagonais) · Corner radii and width deviations (bssa.org.uk)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10061-2003-hex-bar.json steel-bar --size '19 AF' --length-mm 160 --out steel-hex-bar.ifc
```

[IFC](steel-hex-bar.ifc) · [Isometric](steel-hex-bar.png)
