# MFO 1S C75 drywall stud section

A 160 mm cut of the MFO 1S C75 stud fit section. The 0.6 mm sheet forms a 73.8 mm web with two 1.5 mm ribs, flanges 50 and 48 mm high, and 6 mm return lips. The model uses selected bend radii, smooth flange surfaces and an unpunched web.

MFO section drawing (www.mfo.pl MFO-katalog-G-K_ENG.pdf (page 5)) · [EN 14195:2014](https://landingpage.bsigroup.com/LandingPage/Standard?UPI=000000000030251992)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en14195-mfo-cw-drywall-studs.json drywall-stud --size '1S C75' --length-mm 160 --out mfo-cw-drywall-stud.ifc
```

[IFC](mfo-cw-drywall-stud.ifc) · [Isometric](mfo-cw-drywall-stud.png)
