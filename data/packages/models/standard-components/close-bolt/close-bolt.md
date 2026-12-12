# NAS6204-10 undrilled aircraft bolt

Undrilled hex-head aircraft bolt with sized grip and smooth thread envelope. Head bearing plane Z = 0 mm, grip and threaded end along +Z. Size NAS6204.

Source 1 (www.aaestore.com.au NAS6203_THRU_NAS6220.pdf)

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/close-bolt.json aircraft-bolt --size NAS6204 --grip-code 10 --out close-bolt.ifc
```

[IFC](close-bolt.ifc) · [Isometric](close-bolt.png)
