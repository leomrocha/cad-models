# Hot-rolled steel UPN 160 tapered-flange channel

UPN hot-rolled steel section with nominal radii and square cut ends. Section bounding box centered in X and Y, cut end at Z = 0 mm. Size UPN 160.

[Source 1](https://www.dinmedia.de/en/standard/din-en-10365/256887762) · Source 2 (orangebook.arcelormittal.com 265) · Source 3 (orangebook.arcelormittal.com 162)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/en10365-2017-upn.json steel-open-section --size 'UPN 160' --length-mm 320 --out en10365-upn-160-tapered-channel.ifc
```

[IFC](en10365-upn-160-tapered-channel.ifc) · [Isometric](en10365-upn-160-tapered-channel.png)
