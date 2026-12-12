# SPAX-S flat countersunk T25 wood screw 5 × 50 mm

90-degree flat countersunk head with hexalobular drive, helical thread with approximate flank profile and conical point. Countersunk head top Z = 0 mm, point along +Z. Size 5 T25 partial.

SPAX ETA Annex A1 (mcprod.spax.com EUROPEAN_TECHNICAL_ASSESSMENT_ETA-12-0114.PDF (page 14)) · [ISO 10664 socket dimensions](https://www.iso.org/standard/63207.html) · [ISO 4757 Type Z recess](https://www.iso.org/standard/10742.html)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/eta-12-0114-2024-spax-s-countersunk.json wood-screw --size '5 T25 partial' --length-mm 50 --out spax-wood-screw.ifc
```

Use the same generator with `--size '5 Z2 partial'` to select the simplified Type Z drive for this diameter and thread form.

[IFC](spax-wood-screw.ifc) · [Isometric](spax-wood-screw.png)
