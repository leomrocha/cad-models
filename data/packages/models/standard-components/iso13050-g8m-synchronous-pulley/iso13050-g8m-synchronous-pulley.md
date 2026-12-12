# ISO 13050 G8M 34-groove synchronous pulley

An unflanged G8M synchronous pulley with 34 grooves at 8 mm pitch and a Ø20 mm bore. The nominal outside diameter is 84.98 mm. Its 47 mm face width corresponds to the 36 mm designation for an unflanged pulley. Each groove has a 3.43 mm depth and a 1.60 mm bottom chord. The CAD fits the Equation 2 flank to the tabulated crest width and bottom chord.

[ISO 13050:2022](https://www.iso.org/standard/82453.html) · [Profile G groove equation](https://cdn.standards.iteh.ai/samples/82453/0e1d2bcffa7845508a40c1398697a52b/ISO-13050-2022.pdf#page=15) · [Nominal pulley dimensions](https://standards.theiteh.com/catalog/standards/iso/1ab35798-3583-4e07-b16b-3b18be61a4fe/iso-13050-2022)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso13050-2022-profile-g-synchronous-pulleys.json profile-g-pulley --size G8M --width-mm 36 --teeth 34 --bore-mm 20 --out iso13050-g8m-synchronous-pulley.ifc
```

[IFC](iso13050-g8m-synchronous-pulley.ifc) · [Isometric](iso13050-g8m-synchronous-pulley.png)
