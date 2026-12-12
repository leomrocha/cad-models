# ASME B16.5 NPS 2 Class 150 socket-welding flange

An NPS 2 Class 150 raised-face socket-welding flange with a Ø61.9 mm by 18 mm-deep socket, a Ø52.6 mm through bore, and 4 Ø19.05 mm holes on a Ø120.6 mm bolt circle. The socket shoulder separates the two bore diameters.

Dimensions follow Tables 4, 7 and 8 and Section 6.4 of [ASME B16.5:2025](https://www.asme.org/codes-standards/find-codes-standards/b16-5-pipe-flanges-flanged-fittings-nps-1-2-nps-24-metric-inch-standard/2025).

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.5-2025-socket-welding-flanges.json socket-welding-flange --size '2 Class 150' --out asme-b16-5-socket-welding-flange.ifc
```

[IFC](asme-b16-5-socket-welding-flange.ifc) · [Isometric](asme-b16-5-socket-welding-flange.png)
