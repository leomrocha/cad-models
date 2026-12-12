# MFO 1S UD 27 ceiling channel section

A 160 mm cut of the MFO 1S UD 27 ceiling channel. The 0.6 mm steel has a 28.2 mm web and two 27 mm flanges. It uses a selected 0.6 mm rise in the central web band, with smooth flanges and rounded bends.

MFO section drawing (www.mfo.pl MFO-katalog-G-K_ENG.pdf (page 4)) · [EN 13964:2014](https://knowledge.bsigroup.com/products/suspended-ceilings-requirements-and-test-methods)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en13964-mfo-ud-ceiling-channels.json ceiling-ud-profile --size '1S UD 27' --length-mm 160 --out mfo-ud27-ceiling-channel.ifc
```

[IFC](mfo-ud27-ceiling-channel.ifc) · [Isometric](mfo-ud27-ceiling-channel.png)
