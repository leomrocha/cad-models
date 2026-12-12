# Cold-formed welded steel tube SHS 100x100x8

Cold-formed welded steel SHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Size SHS 100x100x8.

[Source 1](https://www.sis.se/en/produkter/metallurgy/iron-and-steel-products/steel-profiles/ss-en-10219-22019/) · Source 2 (www.botopsteelpipes.com EN-10219-2-2019.pdf (page 15)) · Source 3 (www.botopsteelpipes.com EN-10219-2-2019.pdf (page 26))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10219-2-2019-shs.json steel-tube --size 'SHS 100x100x8' --length-mm 240 --out steel-cold-shs-tube.ifc
```

[IFC](steel-cold-shs-tube.ifc) · [Isometric](steel-cold-shs-tube.png)
