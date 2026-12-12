# DIN EN 16983 A125 disc spring with contact flats

Disc spring with opposed annular contact flats, reduced stock thickness and geometric deflection. Lower outer bearing edge Z = 0 mm, inner edge raised in +Z. Size A125.

The A125 free-state geometry has a 125 mm outside diameter, 64 mm bore, 10.6 mm overall height and 7.5 mm reduced stock thickness. Nominal stock thickness is 8 mm. The generator supports 0 to 3.1 mm geometric travel and models sharp edges. Each contact flat uses a radial width of one 150th of the outside diameter.

[Source 1](https://www.dinmedia.de/en/standard/din-en-16983/276635494) · [Source 2](https://cdn.standards.iteh.ai/samples/60822/11938a5eea434ec58d63326f8d396fae/SIST-EN-16983-2017.pdf#page=8)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en16983-group3-research.json disc-spring --size A125 --deflection-mm 0 --out en16983-a125-disc-spring-contact-flats.ifc
```

[IFC](en16983-a125-disc-spring-contact-flats.ifc) · [Isometric](en16983-a125-disc-spring-contact-flats.png)
