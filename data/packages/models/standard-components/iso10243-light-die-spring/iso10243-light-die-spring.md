# ISO 10243 light rectangular-wire die spring

An illustrative eight-turn rectangular-wire spring within the ISO 10243 light-class envelope for a Ø10 mm housing, Ø5 mm guide rod and 32 mm free length. The selected coil is Ø9.2 mm outside with a 1.7 × 1.1 mm rectangular section. ISO 10243 lists an 8.5 N/mm spring rate for this housing designation. The generator also produces an annular assembly envelope from the nominal housing and guide-rod dimensions.

[ISO 10243:2019](https://www.iso.org/standard/75679.html) · [Table 2 light-class dimensions](https://cdn.standards.iteh.ai/samples/75679/939e0c3f102e462aa1e44a93ce011428/ISO-10243-2019.pdf#page=7)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/iso10243-2019-light-die-springs.json die-spring --size '10 x 5' --length-mm 32 --coil 9.2 1.7 1.1 8 --out iso10243-light-die-spring.ifc
```

[IFC](iso10243-light-die-spring.ifc) · [Isometric](iso10243-light-die-spring.png)
