# DIN 9925 RW 20 round-wire shaft snap ring

External round-wire snap ring with flat cut ends in the free state. Shaft axis X = Y = 0 mm, opening along +X, lower wire tangent Z = 0 mm. Size RW 20.

The free RW 20 has a 17.70 mm inside diameter, 2 mm wire and approximately 3 mm between the cut ends. It seats in an 18 mm nominal groove on a 20 mm shaft. The source lists a 1.10 mm groove section radius. The generator provides planar free and seated states. The seated state preserves wire centreline length as the ring expands into the nominal groove.

[Source 1](https://www.dinmedia.de/en/standard/din-9925/309236176) · Source 2 (www.seeger-orbis.com datenblatt_seeger-ringe_Sprengringe_9925_9926_Wellen.pdf)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/din9925-rw-research.json wire-snap-ring --size 'RW 20' --state free --out din9925-rw20-wire-snap-ring.ifc
```

[IFC](din9925-rw20-wire-snap-ring.ifc) · [Isometric](din9925-rw20-wire-snap-ring.png)
