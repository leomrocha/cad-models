# KLH 200 mm 7ss TL cross-laminated timber panel

A 2400 × 1200 × 200 mm KLH 7ss TL panel with seven physical plies. From the bottom face the thicknesses are 30, 30, 20, 40, 20, 30 and 30 mm. The outer two plies at each face share the lengthwise grain direction. The IFC contains one solid per ply.

KLH panel layup table (www.klh.at klh-structural-pre-analysis-tables.pdf (page 5)) · ETA annex (www.klhuk.com klh-eta-en.pdf (page 13)) · [EOTA registry](https://www.eota.eu/etassessments/12293)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/klh-eta-06-0138-clt-panels.json clt-panel --size '200 7ss TL' --length-mm 2400.0 --width-mm 1200.0 --layered --out klh-clt-panel.ifc
```

[IFC](klh-clt-panel.ifc) · [Isometric](klh-clt-panel.png)
