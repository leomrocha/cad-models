# SKF SY 25 TF pillow-block mounting envelope

## Sculta IFC and regeneration

The IFC includes separate cast housing and bearing insert fit envelopes. The SY 505 M footprint is 130 × 36 mm and the cast housing reaches 70.5 mm. The YAR 205-2F insert maintains a Ø25 mm shaft bore with its axis 36.5 mm above the mounting plane. Its locking face sits 19.8 mm forward of the 52 mm spherical outside diameter centre plane. Two 19.5 × 11.5 mm through-slots retain their 102 mm centre spacing. The casting uses a selected outline, and the insert is a single solid representing its combined ring envelopes.

[Generated IFC](skf-sy-pillow-block.ifc) · [Sculta isometric](skf-sy-pillow-block.png)

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/skf-13728-metric-pillow-blocks.json pillow-block --size 'SY 25 TF' --out skf-sy-pillow-block.ifc
```

[ISO 3228:2013](https://www.iso.org/standard/53719.html) · SKF housing catalogue (cdn.skfmediahub.skf.com 0901d196802a2b8f_pdf_preview_medium.pdf - cid-129182 (page 124)) · SKF insert catalogue (cdn.skfmediahub.skf.com 0901d196802a2b8f_pdf_preview_medium.pdf - cid-129182 (page 94))
