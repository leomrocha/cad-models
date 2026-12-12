# BS 8666 Shape 11 H12 L-bar reinforcement

A nominal Ø12 mm B500B bar with a 90° bend and 24 mm inside radius. The outside legs are A = 300 mm vertically and B = 250 mm horizontally. The receipt gives the unrounded and rounded scheduling lengths and the geometric centreline length.

[BS 8666:2020](https://landingpage.bsigroup.com/LandingPage/Undated?UPI=000000000030045759) · Shape 11 drawing (rebar.co.uk Collinsbrochure2024.pdf (page 4)) · Scheduling bend sizes (rebar.co.uk Collinsbrochure2024.pdf (page 8))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/bs8666-2020-shape11-l-bars.json l-rebar --size 'H12 B500B' --leg-a-mm 300 --leg-b-mm 250 --out bs8666-shape11-l-rebar.ifc
```

[IFC](bs8666-shape11-l-rebar.ifc) · [Isometric](bs8666-shape11-l-rebar.png)
