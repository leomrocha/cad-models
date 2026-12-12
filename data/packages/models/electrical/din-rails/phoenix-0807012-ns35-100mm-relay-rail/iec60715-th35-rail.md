# IEC 60715 TH 35-7.5 rail, 100 mm cut

## Sculta IFC and regeneration

The IFC covers the same 35 × 7.5 mm section, 1 mm steel backing and four 15 × 6.2 mm through slots as the 100 mm cut. Its coordinate origin is at one cut end on the bottom mounting plane. The slot centres are 12.5, 37.5, 62.5 and 87.5 mm along Z.

[Generated IFC](iec60715-th35-rail.ifc) · [Sculta isometric](iec60715-th35-rail.png)

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iec60715-2017-th35-rails.json din-rail --size 'TH 35-7.5' --length-mm 100 --slot-pattern '15 x 6.2' --out iec60715-th35-rail.ifc
```

[IEC 60715:2017](https://webstore.iec.ch/en/publication/29026) · TH 35-7.5 section drawing (media.digikey.com 1207649.pdf (page 2)) · 0807012 slot drawing (www.phoenixcontact.com din-rail-ns-35-75-perf-1000mm-0807012 (page 2))
