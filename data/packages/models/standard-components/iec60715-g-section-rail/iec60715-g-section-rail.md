# IEC 60715 G 32 steel mounting rail

A 100 mm G 32 steel rail from IEC 60715 Annex A.6. Section width 32 mm, depth 15 mm, 1.5 mm steel wall, a 16.5 mm opening and a 6 mm depth offset between the two lips. Four 15 × 6.2 mm mounting slots at 25 mm pitch use the Phoenix Contact 1201002 drilling pattern.

G 32 section drawing (meganorm.ru meganorm_295553.png) · [IEC 60715:2017](https://webstore.iec.ch/en/publication/29026) · Phoenix Contact slot drawing (www.mouser.com phoenix_contact_1201002_en.pdf (page 2))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iec60715-2017-g-section-rails.json din-rail --size 'G 32' --length-mm 100 --slot-pattern '15 x 6.2' --out iec60715-g-section-rail.ifc
```

[IFC](iec60715-g-section-rail.ifc) · [Isometric](iec60715-g-section-rail.png)
