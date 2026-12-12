# EN 912 Type C10 80 double-sided cast iron spiked timber plate

Type C10 malleable cast iron ring with conical spikes on both faces. Ring axis X = Y = 0 mm, web midplane Z = 0 mm. Size C10 80.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 84)) · [Source 2](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=3) · [Source 3](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=28) · [Source 4](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=29)

The C10 80 representative has 18 spikes per face on Ø60 mm and Ø70 mm circles, with a Ø49.5 mm ring bore. The generator provides aligned and staggered face patterns. The Ø65 size requires the aligned pattern. The model uses a half-pitch offset for the staggered option and a selected Ø0.7 mm truncated tip. It uses unflattened conical spikes and omits the optional casting webs.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c10-research.json timber-toothed-plate --size 'C10 80' --spike-alignment staggered --out en912-c10-80-timber-toothed-plate.ifc
```

[IFC](en912-c10-80-timber-toothed-plate.ifc) · [Isometric](en912-c10-80-timber-toothed-plate.png)
