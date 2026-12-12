# Hot-finished steel tube SHS 50x50x4

Hot-finished SHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Size SHS 50x50x4.

[DIN EN 10210-2:2019-07](https://www.dinmedia.de/en/standard/din-en-10210-2/306846700) · Annex B section table (www.botopsteelpipes.com EN-10210-2-2019.pdf (page 27)) · Annex B continuation (www.botopsteelpipes.com EN-10210-2-2019.pdf (page 31))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10210-2-2019-shs.json steel-tube --size 'SHS 50x50x4' --length-mm 240 --out steel-shs-tube.ifc
```

[IFC](steel-shs-tube.ifc) · [Isometric](steel-shs-tube.png)
