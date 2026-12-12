# DIN EN 16983 B40 disc spring without contact flats

Disc spring with parallel conical faces, sharp edges and geometric deflection. Lower outer bearing edge Z = 0 mm, inner edge raised in +Z. Size B40. The spring has a Ø40 mm outside diameter, Ø20.40 mm bore, 1.50 mm thickness normal to the cone and 2.65 mm free height. The input file records the Schnorr B40 dimensional example and article 512800. The deflection option sets geometry for assembly fit.

[Source 1](https://www.dinmedia.de/en/standard/din-en-16983/276635494) · [Source 2](https://cdn.standards.iteh.ai/samples/60822/11938a5eea434ec58d63326f8d396fae/SIST-EN-16983-2017.pdf#page=8)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en16983-disc-springs.json disc-spring --size B40 --deflection-mm 0 --out en16983-b40-disc-spring.ifc
```

[IFC](en16983-b40-disc-spring.ifc) · [Isometric](en16983-b40-disc-spring.png)
