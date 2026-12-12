# ISO 22884 R53 swivel castor with Ø200 mm wheel

An R53 top-plate swivel castor with a Ø200 mm wheel, 75 mm hub and Ø25 mm axle. The 230 × 180 mm plate has four M16 clearance holes on 160 × 120 mm centres. The installation height is 235 mm and the swivel offset is 60 mm. The assembly uses separate fork cheeks, a bridge, an axle and a simplified pivot envelope.

[ISO 22884:2004](https://www.iso.org/standard/36543.html) · [Plate dimensions](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=6) · [Swivel offset](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=7) · [Wheel fitting dimensions](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=8)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso22884-2004-castor-top-plates.json industrial-castor --size R53 --wheel-dimensions data/component-recipes/iso22884-2004-industrial-castor-wheels.json --wheel-mm 200 --hub-width-mm 75 --axle-mm 25 --mode swivel --bolt-mm 16 --plate-thickness-mm 10 --fork-thickness-mm 6 --corner-radius-mm 4 --overall-height-mm 235 --offset-mm 60 --out iso22884-r53-swivel-castor.ifc
```

[IFC](iso22884-r53-swivel-castor.ifc) · [Isometric](iso22884-r53-swivel-castor.png)
