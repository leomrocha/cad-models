# ASME B16.5 NPS 4 Class 150 lapped joint flange

An NPS 4 Class 150 flat lapped joint flange with a Ø229 mm outside diameter, Ø116.8 mm minimum bore and a 11 mm corner radius to clear the lap stub end. The flange has 8 Ø19.05 mm holes on a Ø190.5 mm bolt circle.

Dimensions follow Tables 7 and 8 and Section 6.4.3 of [ASME B16.5:2025](https://www.asme.org/codes-standards/find-codes-standards/b16-5-pipe-flanges-flanged-fittings-nps-1-2-nps-24-metric-inch-standard/2025).

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.5-2025-lapped-joint-flanges.json lapped-joint-flange --size '4 Class 150' --out asme-b16-5-lapped-joint-flange.ifc
```

[IFC](asme-b16-5-lapped-joint-flange.ifc) · [Isometric](asme-b16-5-lapped-joint-flange.png)
