# MFO 1S U75 drywall track section

A 160 mm cut of the MFO 1S U75 track fit section. The 0.6 mm sheet forms a 75 mm web with two 1.5 mm ribs and two 40 mm flanges. The model uses selected bend radii and smooth flange surfaces.

MFO section drawing (www.mfo.pl MFO-katalog-G-K_ENG.pdf (page 6)) · [EN 14195:2014](https://landingpage.bsigroup.com/LandingPage/Standard?UPI=000000000030251992)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en14195-mfo-uw-drywall-tracks.json drywall-track --size '1S U75' --length-mm 160 --out mfo-uw-drywall-track.ifc
```

[IFC](mfo-uw-drywall-track.ifc) · [Isometric](mfo-uw-drywall-track.png)
