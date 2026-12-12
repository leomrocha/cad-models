# M16 × 60 HV structural bolting assembly

HV bolt, clearance-bore nut and two separately modeled chamfered washers. Bearing plane Z = 0 mm, tip along +Z. Size M16.

[EN 14399-4:2015](https://www.dinmedia.de/en/standard/din-en-14399-4/207944502) · Annex A clamp table (sahandpoulad.com 14399-4.pdf (page 22)) · [EN 14399-6 washer dimensions](https://cdn.standards.iteh.ai/samples/36674/f96e3f82c4174e3383b501fa660bb5fd/SIST-EN-14399-6-2015.pdf#page=9)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en14399-4-2015-hv-bolting-assemblies.json hv-assembly --size M16 --length-mm 60 --grip-mm 32 --out hv-m16-structural-assembly.ifc
```

[IFC](hv-m16-structural-assembly.ifc) · [Isometric](hv-m16-structural-assembly.png)
