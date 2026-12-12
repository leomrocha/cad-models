# MFO 1S CD 60 ceiling channel section

A 160 mm cut of the MFO 1S CD 60 ceiling channel. The 0.6 mm steel has a 60 × 27 mm envelope, 45° return lips, three ribs in the web and three ribs on each side. The selected lip length is 6 mm from the theoretical sharp corner along the lip centreline.

MFO section drawing (www.mfo.pl MFO-katalog-G-K_ENG.pdf (page 4)) · [EN 13964:2014](https://knowledge.bsigroup.com/products/suspended-ceilings-requirements-and-test-methods)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en13964-mfo-cd-ceiling-channels.json ceiling-cd-profile --size '1S CD 60' --length-mm 160 --out mfo-cd60-ceiling-channel.ifc
```

[IFC](mfo-cd60-ceiling-channel.ifc) · [Isometric](mfo-cd60-ceiling-channel.png)
