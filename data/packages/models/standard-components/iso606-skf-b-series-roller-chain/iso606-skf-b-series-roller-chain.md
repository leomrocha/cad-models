# ISO 606 08B-1 three-pitch roller chain

A straight SKF 08B-1 simplex chain segment with three 12.70 mm pitches, Ø8.51 mm rollers and a 7.75 mm clear width between inner plates. The outer links at both ends leave the terminal pins exposed. The four pins, six plates, two bushes and two rollers remain separate CAD solids. Bushing geometry, clearances and plate contours are CAD selections.

[ISO 606:2015](https://www.iso.org/standard/61232.html) · SKF chain geometry and size table (cdn.skfmediahub.skf.com 095119402ce10246_pdf_preview_medium.pdf (page 77))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso606-2015-skf-b-series-roller-chains.json roller-chain --size 08B-1 --links 3 --start-link outer --out iso606-skf-b-series-roller-chain.ifc
```

[IFC](iso606-skf-b-series-roller-chain.ifc) · [Isometric](iso606-skf-b-series-roller-chain.png)
