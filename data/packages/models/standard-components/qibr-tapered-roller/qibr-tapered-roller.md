# QIBR tapered roller dimensional envelope

Tapered roller fit envelope with flat end faces and nominal cone. Small end Z = 0 mm, larger end along +Z. Size 10.017x17.52x4.

Source 1 (qibr.com tapered-rollers)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/qibr-tapered-rollers.json tapered-roller --size 10.017x17.52x4 --length-mm 17.52 --out qibr-tapered-roller.ifc
```

[IFC](qibr-tapered-roller.ifc) · [Isometric](qibr-tapered-roller.png)
