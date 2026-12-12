# BeA 246 VZHZ construction staple 75 mm

U-shaped construction staple with two symmetric chisel points and CAD bend radii. Crown outside contacts Z = 0 mm, legs along +Z. Size 246 VZHZ.

[ETA Annex 1.5](https://www.dibt.de/pdf_storage/2021/ETA-15%210860%288.06.03-151%2121%29e.pdf#page=9) · [ETA crown dimensions](https://www.dibt.de/pdf_storage/2021/ETA-15%210860%288.06.03-151%2121%29e.pdf#page=15)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/eta-15-0860-bea-246-staples.json staple --size '246 VZHZ' --length-mm 75 --out bea-246-staple.ifc
```

[IFC](bea-246-staple.ifc) · [Isometric](bea-246-staple.png)
