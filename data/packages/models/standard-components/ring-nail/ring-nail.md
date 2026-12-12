# CNA4.0 type 1 40 mm ring-shank nail

Annular ring-shank nail with tapered neck and conical CAD point. Underside of head Z = 0 mm, point along +Z. Size CNA4.0 type 1.

Technical source 1 (www.strongtie.dk eta-04-0013-2019-12-11-cor1.pdf (page 10))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/eta-04-0013-simpson-cna.json nail --size 'CNA4.0 type 1' --length-mm 40 --out ring-nail.ifc
```

[IFC](ring-nail.ifc) · [Isometric](ring-nail.png)
