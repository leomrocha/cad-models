# Rectangular timber GL24h 120x240

Glulam beam envelope with longitudinal chamfers and lamella metadata. Section centered in X and Y, cut end at Z = 0 mm. Size GL24h 120x240.

Technical source 1 (www.schneider-holz.com)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en14080-2013-schneider-glulam.json timber-section --size 'GL24h 120x240' --length-mm 2400 --out timber-glulam-section.ifc
```

[IFC](timber-glulam-section.ifc) · [Isometric](timber-glulam-section.png)
