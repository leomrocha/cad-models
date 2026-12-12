# ISO 606 08B-1 19-tooth Type A sprocket

A 19-tooth Type A sprocket for 08B-1 simplex roller chain, with a 12.70 mm pitch, Ø77.159 mm pitch circle, Ø68.649 mm root circle, Ø82.402 mm selected tip circle, 7.2075 mm tooth width and a nominal Ø20 mm through bore. The tooth form uses the ISO 606 minimum roller seating gap and nominal tooth-side relief.

[ISO 606:2015](https://www.iso.org/standard/61232.html) · SKF chain geometry and size table (cdn.skfmediahub.skf.com 095119402ce10246_pdf_preview_medium.pdf (page 77)) · [BIS equivalent formula tables](https://www.services.bis.gov.in/tmp/PGD30923185_04042024_2.pdf#page=26) · Wippermann tooth-side relief drawing (wippermann.s3.amazonaws.com main-catalogue-wippermann-cat-2015-en.pdf (page 94))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso606-2015-skf-b-series-roller-chains.json roller-chain-sprocket --size 08B-1 --teeth 19 --bore-mm 20.0 --out iso606-b-series-sprocket.ifc
```

[IFC](iso606-b-series-sprocket.ifc) · [Isometric](iso606-b-series-sprocket.png)
