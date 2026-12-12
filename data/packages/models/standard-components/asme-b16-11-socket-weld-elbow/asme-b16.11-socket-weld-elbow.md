# ASME B16.11 NPS 1 Class 3000 90 degree socket-weld elbow

An NPS 1 Class 3000 90° socket-weld elbow. Each Ø34.1 mm socket is 12.5 mm deep and 22.5 mm from the axes intersection to its bottom. The body bore is Ø26.65 mm. The selected bend radius is 20.1875 mm. The shoulders and openings use the ASME dimensions, and the casting joins the socket collars at the inside of the bend.

[ASME B16.11:2021](https://www.asme.org/codes-standards/find-codes-standards/b16-11-forged-fittings-socket-welding-threaded/2021) · Table 6.1-1 (www.alekvs.com ASME-B16.11-2021-Forged-Fittings-Socket-Welding-and-Threaded.pdf (page 19))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/asme-b16.11-2021-socket-weld-elbows.json socket-weld-elbow --size '1 Class 3000' --angle-deg 90 --out asme-b16.11-socket-weld-elbow.ifc
```

[IFC](asme-b16.11-socket-weld-elbow.ifc) · [Isometric](asme-b16.11-socket-weld-elbow.png)
