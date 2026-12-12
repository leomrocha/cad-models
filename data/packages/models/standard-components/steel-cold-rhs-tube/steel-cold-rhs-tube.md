# Cold-formed welded steel tube RHS 150x100x10

Cold-formed welded steel RHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Size RHS 150x100x10.

[Source 1](https://www.sis.se/en/produkter/metallurgy/iron-and-steel-products/steel-profiles/ss-en-10219-22019/) · Source 2 (www.botopsteelpipes.com EN-10219-2-2019.pdf (page 15)) · Source 3 (www.botopsteelpipes.com EN-10219-2-2019.pdf (page 32))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10219-2-2019-rhs.json steel-tube --size 'RHS 150x100x10' --length-mm 240 --out steel-cold-rhs-tube.ifc
```

[IFC](steel-cold-rhs-tube.ifc) · [Isometric](steel-cold-rhs-tube.png)
