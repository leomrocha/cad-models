# ASTM F1554 Grade 36 right-angle anchor rod

Right-angle anchor rod with a circular bend and smooth pitch-diameter projection. Inside hook face Z = 0 mm, projection along +Z and hook leg along +X. Size 3/4-10 UNC Grade 36.

[Technical source 1](https://store.astm.org/standards/f1554) · [Technical source 2](https://store.astm.org/f1554-20.html)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/astm-f1554-2020-anchor-rods.json anchor-rod --size '3/4-10 UNC' --length-in 18 --projection-thread-in 4 --hook-length-in 3 --inside-bend-radius-in 1.5 --out f1554-right-angle-anchor-rod.ifc
```

[IFC](f1554-right-angle-anchor-rod.ifc) · [Isometric](f1554-right-angle-anchor-rod.png)
