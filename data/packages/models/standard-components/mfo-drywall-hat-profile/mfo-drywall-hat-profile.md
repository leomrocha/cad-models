# MFO 71/48/15 drywall hat profile

A 160 mm cut of the MFO 71/48/15 drywall hat profile. The 0.5 mm steel has a 71 mm footprint width, 48 mm body width and 15.5 mm height. The turned flange edges have 3 mm returns and a selected 0.3 mm clear gap. The raised web bead and bend radii use selected fit geometry.

MFO section drawing (www.mfo.pl MFO-katalog-G-K_ENG.pdf (page 10)) · [EN 14195:2014](https://landingpage.bsigroup.com/LandingPage/Standard?UPI=000000000030251992)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en14195-mfo-drywall-hat-profiles.json drywall-hat-profile --size 71/48/15 --length-mm 160 --out mfo-drywall-hat-profile.ifc
```

[IFC](mfo-drywall-hat-profile.ifc) · [Isometric](mfo-drywall-hat-profile.png)
