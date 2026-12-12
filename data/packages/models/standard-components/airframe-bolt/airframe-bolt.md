# AN3-10A undrilled aircraft bolt

Undrilled hex-head aircraft bolt with sized grip and smooth thread envelope. Head bearing plane Z = 0 mm, grip and threaded end along +Z. Size AN3 A.

Source 1 (www.airfasco.com AN3-10A.pdf)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/airframe-bolt.json aircraft-bolt --size 'AN3 A' --grip-code 10 --out airframe-bolt.ifc
```

[IFC](airframe-bolt.ifc) · [Isometric](airframe-bolt.png)
