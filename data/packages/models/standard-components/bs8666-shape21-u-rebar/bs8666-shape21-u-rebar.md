# BS 8666 Shape 21 H12 B500B U-bar

Shape 21 U-bar with a nominal round section and two quarter-circle bends. Outside bottom at Z = 0 mm, outside left at X = 0 mm. Size H12 B500B.

[Technical source 1](https://landingpage.bsigroup.com/LandingPage/Undated?UPI=000000000030045759) · Technical source 2 (rebar.co.uk) · Technical source 3 (rebar.co.uk Collinsbrochure2024.pdf (page 8))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/bs8666-2020-shape21-u-bars.json u-rebar --size 'H12 B500B' --leg-a-mm 300 --width-b-mm 240 --leg-c-mm 250 --out bs8666-shape21-u-rebar.ifc
```

[IFC](bs8666-shape21-u-rebar.ifc) · [Isometric](bs8666-shape21-u-rebar.png)
