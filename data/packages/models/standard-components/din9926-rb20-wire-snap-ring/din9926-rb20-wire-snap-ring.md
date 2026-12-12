# DIN 9926 RB 20 round-wire bore snap ring

Internal round-wire snap ring with flat cut ends in the free state. Housing axis X = Y = 0 mm, opening along +X, lower wire tangent Z = 0 mm. Size RB 20.

The free RB 20 has a 22.30 mm outside diameter, 2 mm wire and approximately 10 mm between the outer edges of the cut ends. It seats in a 22 mm nominal groove in a 20 mm bore. The source lists a 1.10 mm groove section radius. The generator provides planar free and seated states. The seated state preserves wire centreline length as the ring compresses into the nominal groove.

[Source 1](https://www.dinmedia.de/en/standard/din-9926/309236834) · Source 2 (www.seeger-orbis.com datenblatt_seeger-ringe_Sprengringe_9925_9926_Bohrungen.pdf)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/din9926-rb-research.json wire-snap-ring --size 'RB 20' --state free --out din9926-rb20-wire-snap-ring.ifc
```

[IFC](din9926-rb20-wire-snap-ring.ifc) · [Isometric](din9926-rb20-wire-snap-ring.png)
