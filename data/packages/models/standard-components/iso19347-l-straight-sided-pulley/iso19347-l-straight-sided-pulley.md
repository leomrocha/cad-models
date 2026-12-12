# ISO 19347 L-section straight-sided synchronous pulley

An L-section synchronous pulley with 32 grooves, a 9.525 mm pitch, a 23.3 mm face width, and a 20 mm through bore. The 2.67 mm deep slots have straight 20° half-angle flanks and tangent crest and floor transitions.

[ISO 19347:2015](https://www.iso.org/standard/64662.html) · [Straight-sided groove dimensions](https://cdn.standards.iteh.ai/samples/56003/86677ea4519e4cecb685f0db6a2f74f6/ISO-5294-2012.pdf#page=8) · [Minimum pulley face widths](https://cdn.standards.iteh.ai/samples/56003/86677ea4519e4cecb685f0db6a2f74f6/ISO-5294-2012.pdf#page=9)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso19347-2015-synchronous-pulleys.json imperial-timing-pulley --size L --width-mm 19.1 --teeth 32 --bore-mm 20 --out iso19347-l-straight-sided-pulley.ifc
```

[IFC](iso19347-l-straight-sided-pulley.ifc) · [Isometric](iso19347-l-straight-sided-pulley.png)
