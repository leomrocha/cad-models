# ASME B16.11 NPS 1 Class 3000 socket-weld coupling

An NPS 1 Class 3000 full socket-weld coupling. The two Ø34.1 mm sockets are 12.5 mm deep and meet a Ø26.65 mm body bore across the 12.5 mm laying length. The model's overall length is 37.5 mm and its outside diameter is 45.48 mm. The wall is uniform around the sockets, at the table's minimum average thickness.

[ASME B16.11:2021](https://www.asme.org/codes-standards/find-codes-standards/b16-11-forged-fittings-socket-welding-threaded/2021) · Table 6.1-2 (www.alekvs.com ASME-B16.11-2021-Forged-Fittings-Socket-Welding-and-Threaded.pdf (page 21))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.11-2021-socket-weld-couplings.json socket-weld-coupling --size '1 Class 3000' --out asme-b16.11-socket-weld-coupling.ifc
```

[IFC](asme-b16.11-socket-weld-coupling.ifc) · [Isometric](asme-b16.11-socket-weld-coupling.png)
