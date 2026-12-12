# EN 912 Type C11 80 single-sided cast iron spiked timber plate

Type C11 malleable cast iron plate with a bore collar and conical spikes on one face. Bolt axis X = Y = 0 mm, flat underside Z = 0 mm. Size C11 80.

Source 1 (egoin.com Guia-calculo_uniones_estructuras.pdf (page 84)) · [Source 2](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=3) · [Source 3](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=30) · [Source 4](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=31)

The C11 80 representative has 22 spikes on Ø57 mm and Ø69 mm circles and a Ø20.5 mm clear bore. The collar rises 3 mm above the web. The model measures its Ø80 size's 26.5° collar transition from the web plane. The other sizes use the documented 4 mm fillet. The spike geometry uses separate round conical spikes and selected Ø0.7 mm truncated tips.

## Regenerate

Run from the catalogue repository root with the headless Sculta IFC exporter on your path.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/catalogue/en912-c11-research.json timber-toothed-plate --size 'C11 80' --out en912-c11-80-timber-toothed-plate.ifc
```

[IFC](en912-c11-80-timber-toothed-plate.ifc) · [Isometric](en912-c11-80-timber-toothed-plate.png)
