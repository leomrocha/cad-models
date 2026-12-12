# Extruded aluminium rhs section M1.90006

Extruded aluminium RHS nominal section with open bore and square cut ends. Section centered in X and Y, cut end at Z = 0 mm. Die M1.90006.

Aliplast standard profile catalogue (aliplastextrusion.pl Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf (page 8))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/aliplast-2021-rectangular-tubes.json aluminium-tube --size M1.90006 --length-mm 160 --out aluminium-rhs-section.ifc
```

[IFC](aluminium-rhs-section.ifc) · [Isometric](aluminium-rhs-section.png)

## Two-cell die M1.90381

Use `--size M1.90381` to generate the 200 × 20 mm two-cell profile. The CAD uses a 2 mm centre web and applies the earlier Ra value to all bore corners. These details are assumptions based on the nominal dimensions and the later die drawing.

Aliplast two-cell drawing (aliplastextrusion.pl Katalog-profili-standardowych-Extrusion.pdf (page 23))
