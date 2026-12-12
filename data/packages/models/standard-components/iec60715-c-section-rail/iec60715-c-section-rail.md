# IEC 60715 C 40 steel mounting rail

A 160 mm steel C 40 rail from IEC 60715 Annex A.5. The section is 40 mm across and 22.5 mm deep with a 2 mm wall, an 18 mm opening and 5.5 mm lip returns. The section selects a 2 mm inside bend radius within the listed limit.

C-section section drawing (meganorm.ru meganorm_210683.png) · [IEC 60715:2017](https://webstore.iec.ch/en/publication/29026)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iec60715-2017-c-section-rails.json din-rail --size 'C 40' --length-mm 160 --out iec60715-c-section-rail.ifc
```

[IFC](iec60715-c-section-rail.ifc) · [Isometric](iec60715-c-section-rail.png)
