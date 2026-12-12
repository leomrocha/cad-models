# MFO UA 75 slotted door jamb section

A 160 mm cut of the MFO UA 75 door jamb mounting section. The 2 mm steel has a 73.8 mm web and two 40 mm flanges. It has four nominal 40 × 8.2 mm slots in two rows on 34 mm centres with a 60 mm longitudinal pitch. The model uses a selected 2 mm inside bend radius.

MFO section and slot drawing (www.mfo.pl MFO-katalog-G-K_ENG.pdf (page 9)) · [EN 10162:2003](https://knowledge.bsigroup.com/products/cold-rolled-steel-sections-technical-delivery-conditions-dimensional-and-cross-sectional-tolerances)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10162-mfo-ua-door-jambs.json door-jamb-profile --size 'UA 75' --length-mm 160 --out mfo-ua-door-jamb.ifc
```

[IFC](mfo-ua-door-jamb.ifc) · [Isometric](mfo-ua-door-jamb.png)
