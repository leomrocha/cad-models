# MS21061L3K one-lug floating aircraft nutplate

One-lug floating aircraft nutplate with a separate cage and smooth-bore nut. Mounting face Z = 0, nut centre at X = Y = 0, both rivet holes on +X. Size MS21061L3K.

[Source 1](https://everyspec.com/MS-Specs/MS2/MS21000-MS21999/MS21061G_10114/) · [Source 2](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206393)

The MS21061L3K representative has two rivet holes on one lug. The nearest hole is 0.344 in from the nut axis and the holes are 0.312 in apart. The K suffix uses the 100° dimpled profile. The generator covers eight thread sizes, with both lubricant options and plain or dimpled mounting holes where the drawing permits them. The modeled nut moves within 0.030 in of the cage centre. The retention rails, captive nut contour, smooth fit bore, dimple wall thickness and outer outline are CAD selections. The geometry is based on the public MS21061G drawing. NASM21061 is the successor designation.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/ms21061g.json floating-nutplate --size MS21061L3K --out ms21061l3k-floating-aircraft-nutplate.ifc
```

[IFC](ms21061l3k-floating-aircraft-nutplate.ifc) · [Isometric](ms21061l3k-floating-aircraft-nutplate.png)
