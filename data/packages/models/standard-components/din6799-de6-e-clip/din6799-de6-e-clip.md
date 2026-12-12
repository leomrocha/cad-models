# DIN 6799 DE-6 radial E-clip

Three-prong E-clip with an idealized free-state assembly outline. Groove axis X = Y = 0 mm, opening along +X, lower face Z = 0 mm. Size DE-6.

The DE-6 fits a 6 mm nominal groove on 7–9 mm shafts. It has a 0.70 mm sheet thickness, a 5.26 mm free opening and an 11.80 mm free outside diameter. The published minimum groove width is 0.74 mm. The idealized seated geometry has three contacts on the nominal groove circle and stays within the 12.30 mm installed clearance limit. These assembly models use selected prong and relief profiles.

[Source 1](https://www.dinmedia.de/de/norm/din-6799/399915336) · Source 2 (www.rotorclip.com de.pdf (page 1))

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/din6799-de-research.json e-clip --size DE-6 --state free --out din6799-de6-e-clip.ifc
```

[IFC](din6799-de6-e-clip.ifc) · [Isometric](din6799-de6-e-clip.png)
