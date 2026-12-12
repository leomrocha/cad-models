# EN 14399-3 HR M16 × 80 structural bolting assembly

HR bolt, clearance-bore nut and two separately modeled chamfered washers. Bearing plane Z = 0 mm, tip along +Z. Size M16. The 48 mm grip and two 4 mm washers give a 56 mm clamp length.

[EN 14399-3:2015](https://www.dinmedia.de/en/standard/din-en-14399-3/207944385) · Table A.1 clamp ranges (sepandpitch.com BS-EN-14399-3-2015.pdf (page 22)) · Table A.3 two-washer grips (sepandpitch.com BS-EN-14399-3-2015.pdf (page 28)) · [EN 14399-6 washer dimensions](https://cdn.standards.iteh.ai/samples/36674/f96e3f82c4174e3383b501fa660bb5fd/SIST-EN-14399-6-2015.pdf#page=9)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en14399-3-2015-hr-bolting-assemblies.json hr-assembly --size M16 --length-mm 80 --grip-mm 48 --out hr-m16-structural-assembly.ifc
```

[IFC](hr-m16-structural-assembly.ifc) · [Isometric](hr-m16-structural-assembly.png)
