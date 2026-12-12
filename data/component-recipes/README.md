# Standard component generation recipes

The JSON recipes contain reviewed dimensions and part options derived from the cited standards and drawings. The generator converts those inputs to Sculta geometry and exports IFC using the headless Sculta IFC add-on.

Run from the repository root with Python 3 and `sculta-ifc` available on your path. Use `--sculta-ifc` to supply a different executable path. The destination directory must exist and have room for the export above the 20 GB free-space floor.

```sh
python scripts/generate-component.py --dimensions data/component-recipes/ms20470h.json list
python scripts/generate-component.py --dimensions data/component-recipes/ms20470h.json \
  solid-rivet --size AD4 --length-code 6 --out MS20470AD4-6.ifc
```

| Recipe | Command | Representative inputs |
|---|---|---|
| [ISO 4026:2003](iso4026-2003.json) | `flat-point-set-screw` | `--size M6 --length-mm 12` |
| [ISO 4027:2003](iso4027-2003.json) | `cone-point-set-screw` | `--size M4 --length-mm 5` or `--size M6 --length-mm 12` |
| [ISO 4028:2003](iso4028-2003.json) | `dog-point-set-screw` | `--size M6 --length-mm 12 --dog-length-mm 3.2` or `--size M6 --length-mm 8` |
| [ISO 4029:2003](iso4029-2003.json) | `cup-point-set-screw` | `--size M6 --length-mm 12` |
| [ISO 10642:2026](iso10642-2026.json) | `countersunk-screw` | `--size M12 --length-mm 70` or `--size M12 --length-mm 70 --fully-threaded` |
| [ISO 15977:2002](iso15977-2002.json) | `open-blind-rivet` | `--size 4 --length-mm 12` or `--size 4.8 --length-mm 20 --mandrel-projection-mm 31` |
| [ISO 15978:2002](iso15978-2002.json) | `open-blind-rivet` | `--size 4 --length-mm 12` |
| [ISO 15979:2002](iso15979-2002.json) | `open-blind-rivet` | `--size 4 --length-mm 30` |
| [ISO 15980:2002](iso15980-2002.json) | `open-blind-rivet` | `--size 4 --length-mm 16` |
| [ISO 15973:2000](iso15973-2000.json) | `closed-blind-rivet` | `--size 4 --length-mm 12.5` |
| [ISO 15974:2000](iso15974-2000.json) | `closed-blind-rivet` | `--size 4 --length-mm 12.5` |
| [ISO 15975:2002](iso15975-2002.json) | `closed-blind-rivet` | `--size 4.8 --length-mm 11` |
| [MS20470H](ms20470h.json) | `solid-rivet` | `--size AD4 --length-code 6` |
| [MS20426L](ms20426l.json) | `solid-rivet` | `--size AD4 --length-code 6` |
| [MS16555C](ms16555c.json) | `precision-dowel` | `--size MS16555-29` |
| [MS27039F](ms27039f.json) | `aircraft-screw` | `--size 10-32 --length-code 13` or `--size 8-32 --length-code 9 --material-code DD` |
| [MS24693K](ms24693k.json) | `aircraft-screw` | `--size 10-32 --length-code 272 --material-code C` or `--size 4-48 --length-code 206 --material-code suffix-B` |
| [MS20002E](ms20002e.json) | `countersunk-washer` | `--size MS20002C4` |
| [MS35338L](ms35338l.json) | `spring-washer` | `--size MS35338-44` |
| [MS35333K](ms35333k.json) | `tooth-washer` | `--size MS35333-39` |
| [MS35335H](ms35335h.json) | `tooth-washer` | `--size MS35335-33` |
| [MS45904C](ms45904c.json) | `tooth-washer` | `--size MS45904-818` |
| [MS21075H](ms21075h.json) | `floating-nutplate` | `--size MS21075L3N --float-x-in 0.020` |
| [MS21061G](ms21061g.json) | `floating-nutplate` | `--size MS21061L3K --float-y-in 0.030` |
| [MS21055G](ms21055g.json) | `nutplate` | `--size MS21055L3K` |
| [MS21069G](ms21069g.json) | `nutplate` | `--size MS21069L3K` |
| [MS51830G](ms51830g.json) | `key-locked-insert` | `--size MS51830CA106L` |
| [MS51831H](ms51831h.json) | `key-locked-insert` | `--size MS51831CA209L` |
| [MS51832E](ms51832e.json) | `key-locked-insert` | `--size MS51832CA102L` |
| [MS21208B](ms21208b.json) | `helical-insert` | `--size MS21208C4-15` |
| [MS21209E](ms21209e.json) | `helical-insert` | `--size MS21209F6-20L` |
| [ISO 8735:1997](iso8735-1997.json) | `tapped-dowel-pin` | `--size 'A 10' --length-mm 40` |
| [ISO 8736:1986](iso8736-1986.json) | `tapped-taper-pin` | `--size 'B 12' --length-mm 60` |
| [ISO 8737:1986](iso8737-1986.json) | `external-thread-taper-pin` | `--size 12 --length-mm 100` |
| [ISO 8738:1986](iso8738-1986.json) | `plain-washer` | `--size 8` |
| [ISO 2340:1986](iso2340-1986.json) | `headless-clevis-pin` | `--size 'B 20' --length-mm 100` |
| [ISO 2341:1986](iso2341-1986.json) | `clevis-pin` | `--size 'B 8' --length-mm 40` |
| [ISO 1234:1997](iso1234-1997.json) | `split-pin` | `--size 2 --length-mm 20` |
| [ISO 2338:1997](iso2338-1997.json) | `unhardened-parallel-pin` | `--size 12 --length-mm 40 --fit m6 --material St` |
| [ISO 8734:1997](iso8734-1997.json) | `parallel-dowel-pin` | `--size 6 --length-mm 30 --material-form A` |
| [ISO 8733:1997](iso8733-1997.json) | `unhardened-tapped-dowel-pin` | `--size 25 --length-mm 80 --material St` |
| [ISO 2339:1986](iso2339-1986.json) | `taper-pin` | `--size 6 --length-mm 30 --pin-type A` |
| [ISO 13337:2009](iso13337-2009.json) | `light-slotted-spring-pin` | `--size 6 --length-mm 30 --material St --chamfer-ends 2` |
| [ISO 8752:2009](iso8752-2009.json) | `slotted-spring-pin` | `--size 6 --length-mm 30 --material St --chamfer-ends 2` |
| [ISO 8748:2007](iso8748-2007.json) | `coiled-spring-pin` | `--size 8 --length-mm 40 --material St` |
| [ISO 8751:2007](iso8751-2007.json) | `coiled-spring-pin` | `--size 5 --length-mm 26 --material St` |
| [ISO 8750:2007](iso8750-2007.json) | `coiled-spring-pin` | `--size 6 --length-mm 30 --material St` |
| [EN 10365:2017 UPN](en10365-2017-upn.json) | `steel-open-section` | `--size "UPN 160" --length-mm 320` |
| [EN 10365:2017 IPN](en10365-2017-ipn.json) | `steel-open-section` | `--size "IPN 180" --length-mm 400` |
| [EN 10365:2017 IPE](en10365-2017-ipe.json) | `steel-open-section` | `--size "IPE 100" --length-mm 300` |
| [EN 10365:2017 UPE](en10365-2017-upe.json) | `steel-open-section` | `--size "UPE 100" --length-mm 300` |
| [EN 10365:2017 HE](en10365-2017-he.json) | `steel-open-section` | `--size "HE 100 A" --length-mm 300` |
| [EN 10056-1:2017 angles](en10056-1-2017-angle.json) | `steel-open-section` | `--size "L 50x50x5" --length-mm 300` |
| [EN 10055:1995 tees](en10055-1995-tee.json) | `steel-open-section` | `--size "T 50" --length-mm 300` |
| [EN 10060:2003 round bars](en10060-2003-round-bar.json) | `steel-bar` | `--size 20 --length-mm 160` |
| [EN 10059:2003 square bars](en10059-2003-square-bar.json) | `steel-bar` | `--size 20 --length-mm 160 --corner-radius-mm 0` |
| [EN 10061:2003 hexagonal bars](en10061-2003-hex-bar.json) | `steel-bar` | `--size 19 --length-mm 160 --corner-radius-mm 0` |
| [EN 10058:2018 flat bars and wide flats](en10058-2018-flat-bar.json) | `steel-bar` | `--size 40x8 --length-mm 160` |
| [EN 10210-2:2019 circular hollow sections](en10210-2-2019-chs.json) | `steel-tube` | `--size 'CHS 48.3x3.2' --length-mm 240` |
| [EN 10210-2:2019 square hollow sections](en10210-2-2019-shs.json) | `steel-tube` | `--size 'SHS 50x50x4' --length-mm 240` |
| [EN 10210-2:2019 rectangular hollow sections](en10210-2-2019-rhs.json) | `steel-tube` | `--size 'RHS 90x50x4' --length-mm 240` |
| [EN 10210-2:2019 elliptical hollow sections](en10210-2-2019-ehs.json) | `steel-tube` | `--size 'EHS 200x100x8' --length-mm 240` |
| [EN 10219-2:2019 cold-formed circular hollow sections](en10219-2-2019-chs.json) | `steel-tube` | `--size 'CHS 48.3x4' --length-mm 240` |
| [EN 10219-2:2019 cold-formed square hollow sections](en10219-2-2019-shs.json) | `steel-tube` | `--size 'SHS 100x100x8' --length-mm 240` |
| [EN 10219-2:2019 cold-formed rectangular hollow sections](en10219-2-2019-rhs.json) | `steel-tube` | `--size 'RHS 150x100x10' --length-mm 240` |
| [EN 10219-2:2019 cold-formed elliptical hollow sections](en10219-2-2019-ehs.json) | `steel-tube` | `--size 'EHS 200x100x8' --length-mm 240` |
| [Aliplast 2021 round aluminium tubes](aliplast-2021-round-tubes.json) | `aluminium-tube` | `--size M1.90242 --length-mm 160` |
| [Aliplast 2021 square aluminium tubes](aliplast-2021-square-tubes.json) | `aluminium-tube` | `--size M1.90024 --length-mm 160` |
| [Aliplast 2021 rectangular aluminium tubes](aliplast-2021-rectangular-tubes.json) | `aluminium-tube` | `--size M1.90006 --length-mm 160` |
| [Aliplast 2021 equal and unequal aluminium angles](aliplast-2021-angles.json) | `aluminium-open-section` | `--size M1.90019 --length-mm 160` |
| [Aliplast 2021 aluminium channels](aliplast-2021-channels.json) | `aluminium-open-section` | `--size M1.90367 --length-mm 160` |
| [Aliplast 2021 aluminium tees](aliplast-2021-tees.json) | `aluminium-open-section` | `--size M1.90126 --length-mm 160` |
| [Aliplast 2021 round aluminium bars](aliplast-2021-round-bars.json) | `aluminium-bar` | `--size M1.90135 --length-mm 160` |
| [Aliplast 2021 square aluminium bars](aliplast-2021-square-bars.json) | `aluminium-bar` | `--size M1.90043 --length-mm 160` |
| [Aliplast 2021 flat aluminium bars](aliplast-2021-flat-bars.json) | `aluminium-bar` | `--size M1.90152 --length-mm 160` |
| [EN 1313-1:2010 sawn softwood sizes](en1313-1-2010-sawn-softwood.json) | `timber-section` | `--size 'sawn 50x150' --length-mm 2400` |
| [Svenskt Trä planed timber sizes with EN 336:2013 metadata](en336-2013-planed-timber.json) | `timber-section` | `--size 'planed 45x145' --length-mm 2400` |
| [Schneider EN 14080:2013 rectangular glulam](en14080-2013-schneider-glulam.json) | `timber-section` | `--size 'GL24h 120x240' --length-mm 2400` |
| [Metsä Kerto S-beam EN 14374:2004 LVL](en14374-2004-metsa-kerto-lvl-s-beams.json) | `timber-section` | `--size 45x300 --length-mm 2400` |
| [EN 1092-1:2018 Type 01 steel plate flanges](en1092-1-2018-type01-plate-flanges.json) | `plate-flange` | `--size 'DN100 PN16' --facing B1` or `--size 'DN1200 PN10' --bore-mm 1224` |
| [EN 1092-1:2018 Type 05 steel blind flanges](en1092-1-2018-type05-blind-flanges.json) | `blind-flange` | `--size 'DN100 PN16' --facing B1` or `--size 'DN200 PN400'` |
| [EN 1514-1 KLINGER IBC flat gaskets](en1514-1-klinger-ibc-flat-gaskets.json) | `flat-gasket` | `--size 'DN100 PN16' --thickness-mm 2 --material C-4430` |
| [EN 1514-1 full-face flat gaskets](en1514-1-ff-flat-gaskets.json) | `flat-gasket` | `--size 'DN100 PN16' --thickness-mm 2` or `--size 'DN80 PN6' --thickness-mm 1.5` |
| [EN 1514-1:1997 tongue-and-groove flat gaskets](en1514-1-1997-tg-flat-gaskets.json) | `flat-gasket` | `--size 'DN100 PN16' --thickness-mm 2` |
| [EN 1514-1:1997 spigot-and-recess flat gaskets](en1514-1-1997-sr-flat-gaskets.json) | `flat-gasket` | `--size 'DN100 PN16' --thickness-mm 2` |
| [ASME B16.9-2024 long-radius butt-weld elbows](asme-b16.9-2024-long-radius-elbows.json) | `butt-weld-elbow` | `--size 4 --angle-deg 90 --wall-mm 6.02` or `--size 1-1/2 --angle-deg 45 --wall-mm 3.68` |
| [ASME B16.9-2024 short-radius butt-weld elbows](asme-b16.9-2024-short-radius-elbows.json) | `butt-weld-elbow` | `--size 4 --angle-deg 90 --wall-mm 6.02` |
| [ASME B16.9-2024 3D-radius butt-weld elbows](asme-b16.9-2024-3d-radius-elbows.json) | `butt-weld-elbow` | `--size 4 --angle-deg 45 --wall-mm 6.02` |
| [ASME B16.9-2024 long-radius returns](asme-b16.9-2024-long-radius-returns.json) · [Short-radius returns](asme-b16.9-2024-short-radius-returns.json) | `butt-weld-return` | `--size 4 --wall-mm 6.02` |
| [ASME B16.9-2024 straight butt-weld tees](asme-b16.9-2024-straight-tees.json) | `butt-weld-tee` | `--size 4 --wall-mm 6.02` or `--size 26 --wall-mm 12 --outlet-mm 500` |
| [ASME B16.9-2024 reducing outlet tees](asme-b16.9-2024-reducing-tees.json) | `butt-weld-tee` | `--size '4 x 2' --wall-mm 6.02 --outlet-wall-mm 3.91` |
| [ASME B16.9-2024 straight butt-weld crosses](asme-b16.9-2024-straight-crosses.json) | `butt-weld-cross` | `--size 4 --wall-mm 6.02` |
| [ASME B16.9-2024 concentric and eccentric butt-weld reducers](asme-b16.9-2024-reducers.json) | `butt-weld-reducer` | `--size '6 x 4' --wall-mm 7.11 --small-wall-mm 6.02 --alignment eccentric` |
| [ASME B16.9-2024 ellipsoidal butt-weld caps](asme-b16.9-2024-caps.json) | `butt-weld-cap` | `--size 4 --wall-mm 6.02` or `--size 48 --wall-mm 35 --length-mm 385` |
| [ASME B16.11-2021 socket-weld couplings](asme-b16.11-2021-socket-weld-couplings.json) | `socket-weld-coupling` | `--size '1 Class 3000'` or `--size '1/2 Class 9000' --form half` |
| [ASME B16.11-2021 socket-weld caps](asme-b16.11-2021-socket-weld-caps.json) | `socket-weld-cap` | `--size '1 Class 3000'` or `--size '1/2 Class 9000' --end-wall-mm 13` |
| [ASME B16.11-2021 socket-weld elbows](asme-b16.11-2021-socket-weld-elbows.json) | `socket-weld-elbow` | `--size '1 Class 3000' --angle-deg 90` or `--size '2 Class 6000' --angle-deg 45` |
| [ASME B16.11-2021 equal socket-weld tees](asme-b16.11-2021-socket-weld-tees.json) | `socket-weld-tee` | `--size '1 Class 3000'` or `--size '1/2 Class 9000' --center-to-bottom-mm 24` |
| [ASME B16.11-2021 equal socket-weld crosses](asme-b16.11-2021-socket-weld-crosses.json) | `socket-weld-cross` | `--size '1 Class 3000'` or `--size '1/2 Class 9000' --center-to-bottom-mm 24` |
| [KLH cross-laminated timber panels, ETA-06/0138](klh-eta-06-0138-clt-panels.json) | `clt-panel` | `--size '200 7ss TL' --length-mm 2400 --width-mm 1200 --layered` |
| [EN 14374 Metsä Kerto LVL Q-panels](metsa-en14374-kerto-lvl-q-panels.json) | `lvl-panel` | `--size 39 --length-mm 2000 --width-mm 900 --layered` or `--size '21 II-I-II' --length-mm 2400 --width-mm 1200` |
| [BS 4483:2025 welded reinforcement fabrics](bs4483-2025-welded-fabrics.json) | `welded-reinforcement-fabric` | `--size B785` or `--size B785 --length-mm 4600 --width-mm 2200 --longitudinal-overhangs-mm 112 88` |
| [IEC 60715 TH 35 manufacturer mounting rails](iec60715-2017-th35-rails.json) | `din-rail` | `--size 'TH 35-7.5' --length-mm 100 --slot-pattern '15 x 6.2'` or `--size 'TH 35-15' --length-mm 2000` |
| [IEC 60715 Annex A top-hat mounting rails](iec60715-2017-annex-a-top-hat-rails.json) | `din-rail` | `--size 'TH 15-5.5' --length-mm 160 --slot-pattern '12 x 4.2'` or `--size 'TH 35-15 2.3 mm' --length-mm 160` or `--size 'TH 75-25' --length-mm 160` |
| [IEC 60715 C-section mounting rails](iec60715-2017-c-section-rails.json) | `din-rail` | `--size 'C 40' --length-mm 160` |
| [IEC 60715 G 32 mounting rails](iec60715-2017-g-section-rails.json) | `din-rail` | `--size 'G 32' --length-mm 100 --slot-pattern '15 x 6.2'` |
| [EN 14195 MFO CW drywall studs](en14195-mfo-cw-drywall-studs.json) | `drywall-stud` | `--size '1S C75' --length-mm 2600` or `--size '1E C50' --length-mm 2600 --thickness-mm 0.5` |
| [EN 14195 MFO UW drywall tracks](en14195-mfo-uw-drywall-tracks.json) | `drywall-track` | `--size '1S U75' --length-mm 3000` or `--size '1E U50' --length-mm 4000 --thickness-mm 0.5` |
| [EN 10162 MFO UA door jambs](en10162-mfo-ua-door-jambs.json) | `door-jamb-profile` | `--size 'UA 75' --length-mm 3000` or `--size 'UA 50' --length-mm 2500 --first-slot-center-mm 35` |
| [EN 13964 MFO CD ceiling channels](en13964-mfo-cd-ceiling-channels.json) | `ceiling-cd-profile` | `--size '1S CD 60' --length-mm 3000` or `--size '1S CD 60' --length-mm 4000 --lip-length-mm 7` |
| [EN 13964 MFO UD ceiling channels](en13964-mfo-ud-ceiling-channels.json) | `ceiling-ud-profile` | `--size '1S UD 27' --length-mm 3000` or `--size '1E UD' --length-mm 2600 --flange-height-mm 23` |
| [EN 14195 MFO drywall hat profiles](en14195-mfo-drywall-hat-profiles.json) | `drywall-hat-profile` | `--size 71/48/15 --length-mm 1500` or `--size 71/48/15 --length-mm 3000 --thickness-mm 0.6 --hem-length-mm 4` |
| [SKF single-row deep-groove ball bearings, ISO 15 mounting envelopes](iso15-2017-skf-deep-groove.json) | `bearing-envelope` | `--size 6204` |
| [SKF metric SY and SYJ cast pillow-block units](skf-13728-metric-pillow-blocks.json) | `pillow-block` | `--size 'SY 25 TF'` or `--size 'SYJ 75 TF'` |
| [SKF metric FY and FYJ cast square-flanged units](skf-13728-metric-square-flange-units.json) | `square-flanged-bearing` | `--size 'FY 25 TF'` or `--size 'FYJ 75 TF'` |
| [SKF metric FYTB and FYTJ cast oval-flanged units](skf-13728-metric-oval-flange-units.json) | `oval-flanged-bearing` | `--size 'FYTB 25 TF'` or `--size 'FYTJ 50 TF'` |
| [SKF metric FYC cast round-flanged units](skf-13728-metric-round-flange-units.json) | `round-flanged-bearing` | `--size 'FYC 25 TF'` or `--size 'FYC 65 TF'` |
| [SKF single-row angular-contact ball bearings, ISO 15 mounting envelopes](iso15-2017-skf-angular-contact.json) | `bearing-envelope` | `--size 7205` |
| [SKF single-row cylindrical roller bearings, ISO 15 mounting envelopes](iso15-2017-skf-cylindrical-roller.json) | `bearing-envelope` | `--size 206` |
| [SKF NA needle roller bearings with machined rings, ISO 1206 mounting envelopes](iso1206-2023-skf-na-needle.json) | `bearing-envelope` | `--size 'NA 4904'` or `--size 'NA 4904 2RS'` |
| [SKF single-direction flat-back thrust ball bearings, ISO 104 mounting envelopes](iso104-2015-skf-single-direction-thrust.json) | `bearing-envelope` | `--size 51104` |
| [SKF metric single-row tapered bearings, ISO 355 mounting envelopes](iso355-2019-skf-metric-single-row-tapered.json) | `bearing-envelope` | `--size 30205` or `--size '32004 X'` |
| [SKF PTFE composite plain and flanged wrapped bushes, ISO 3547-1 mounting envelopes](iso3547-1-2018-skf-ptfe-wrapped-bushes.json) | `wrapped-bush` | `--size 'PCM 202315 E'` or `--size 'PCMF 202315 E'` |
| [Schaeffler LR NPPU crowned yoke track rollers](schaeffler-lr-nppu-crowned-track-rollers.json) | `track-roller` | `--size LR203NPPU` |
| [THK 515-1E closed LM linear ball bushes](thk-515-1e-lm-closed-linear-bushes.json) | `linear-bush` | `--size LM20UU` or `--size LM3` |
| [SKF LBCF A open linear ball bushes with nominal CAD retaining grooves](skf-lbcf-a-open-linear-bushes.json) | `linear-bush` | `--size 'LBCF 20 A'` |
| [Ewellix LBCF open linear ball bushes with DIN-style mounting grooves](ewellix-lbcf-open-linear-bushes.json) | `linear-bush` | `--size 'LBCF 20 D'` |
| [SAMICK 2402E round-flange LMF linear ball bushes](samick-2402e-lmf-round-flange-linear-bushes.json) | `linear-bush` | `--size LMF20UU` or `--size LMF08SUU` |
| [HIWIN HGR R top-mounted guide rails, symmetric hole patterns](hiwin-gw-05-8-hgr-r-guide-rails.json) | `guide-rail` | `--size HGR15R --length-mm 180` |
| [HIWIN HGW and QHW four-hole flanged guide blocks](hiwin-hgw-qhw-flanged-guide-blocks.json) | `guide-block` | `--size HGW15CC` or `--size QHW25HC` |
| [SKF 6116 unsealed GE E and ES spherical plain bearings](skf-6116-ge-e-es-spherical-plain-bearings.json) | `spherical-plain-bearing` | `--size 'GE 20 ES' --tilt-deg 6` |
| [SKF 6116 SI and SIA female spherical rod ends](skf-6116-si-female-rod-ends.json) | `rod-end` | `--size 'SI 20 ES' --tilt-deg 6` or `--size 'SIL 20 ES'` |
| [SKF 6116 SA and SAA male spherical rod ends](skf-6116-sa-male-rod-ends.json) | `rod-end` | `--size 'SA 20 ES' --tilt-deg 6` or `--size 'SAL 20 ES'` |
| [ISO 3290-1:2014 steel bearing balls, qualified nominal sizes](iso3290-1-2014-steel-bearing-balls.json) | `bearing-ball` | `--size 6.35` |
| [ISO 3096:2018 rounded-end steel needle rollers](iso3096-2018-rounded-needle-rollers.json) | `needle-roller` | `--size 3 --length-mm 13.8` |
| [ISO 12297-1:2021 cylindrical steel rollers, qualified straight-profile sizes](iso12297-1-2021-cylindrical-rollers.json) | `cylindrical-roller` | `--size 4 --length-mm 6 --corner-radius-mm 0.4` |
| [Alufab metric square four-slot aluminium fit profiles](alufab-metric-four-sided-t-slots.json) | `aluminium-t-slot` | `--size TS40-40M --length-mm 160` |
| [Alufab metric rectangular six-slot aluminium fit profiles](alufab-metric-six-slot-rectangles.json) | `aluminium-t-slot` | `--size TS20-40M --length-mm 160` |
| [Alufab metric square profiles with one or two active slots](alufab-metric-square-closed-face-t-slots.json) | `aluminium-t-slot` | `--size 'TS20-20M BISLOT AD' --length-mm 160` |
| [Simpson CNA connector nails, ETA-04/0013](eta-04-0013-simpson-cna.json) | `nail` | `--size 'CNA4.0 type 1' --length-mm 40` or `--size 'CNA4.0 type 2' --length-mm 40 --head-diameter-mm 8` |
| [BeA 246 wide-crown construction staples, ETA-15/0860](eta-15-0860-bea-246-staples.json) | `staple` | `--size '246 VZHZ' --length-mm 75` or `--size '246 NRHZ' --length-mm 160` |
| [DIN 571:2016-12 partially threaded coach screws](din571-2016-coach-screws.json) | `wood-screw` | `--size 8 --length-mm 50 --thread-length-mm 35` |
| [SPAX-S flat countersunk wood screws, ETA-12/0114 Annex A1](eta-12-0114-2024-spax-s-countersunk.json) | `wood-screw` | `--size '5 T25 partial' --length-mm 50` or `--size '5 Z2 full' --length-mm 50` |
| [EN 10230-1:1999 round flat-head plain wire nails](en10230-1-1999-round-flat-wire-nails.json) | `nail` | `--size '3.4 flat' --length-mm 70` (overall length) |
| [ASTM F1554-20 uncoated anchor rods](astm-f1554-2020-anchor-rods.json) | `anchor-rod` | `--size '3/4-10 UNC' --length-in 18 --projection-thread-in 4 --head-form heavy-hex` or `--size '1 1/2-8 UN' --length-in 24 --projection-thread-in 24 --grade 55` |
| [EN 14399-4:2015 HV bolting assemblies with EN 14399-6 washers](en14399-4-2015-hv-bolting-assemblies.json) | `hv-assembly` | `--size M16 --length-mm 60 --grip-mm 32` |
| [EN 14399-3:2015 HR bolting assemblies with two EN 14399-6 washers](en14399-3-2015-hr-bolting-assemblies.json) | `hr-assembly` | `--size M16 --length-mm 80 --grip-mm 48` |
| [BS 4449:2005+A3:2016 straight reinforcement bars](bs4449-2016-reinforcing-bars.json) | `rebar` | `--size 16 --length-mm 6000 --grade B500C` or `--size 12 --length-mm 160 --ribs` |
| [BS 8666:2020 Shape 21 U-bars](bs8666-2020-shape21-u-bars.json) | `u-rebar` | `--size 'H12 B500B' --leg-a-mm 300 --width-b-mm 240 --leg-c-mm 250` |
| [BS 8666:2020 Shape 11 L-bars](bs8666-2020-shape11-l-bars.json) | `l-rebar` | `--size 'H12 B500B' --leg-a-mm 300 --leg-b-mm 250` |
| [Bolte SD1 installed shear studs, ETA-11/0120](iso13918-2017-bolte-sd1-installed-studs.json) | `shear-stud` | `--size 22 --length-mm 125` or `--size 25 --length-mm 163.5 --head-diameter-mm 40` |
| [ASTM F436/F436M-24 square and rectangular beveled washers](astm-f436-2024-beveled-washers.json) | `beveled-washer` | `--size "3/4 square beveled"` or `--size "M16 clipped square beveled" --transverse-width-mm 50` |
| [ASTM F436/F436M-24 circular hardened washers](astm-f436-2024-circular-washers.json) | `plain-washer` | `--size M16 --washer-form clipped` or `--size "1/2" --washer-form extra-thick` |
| [EN 14399-9:2018 direct tension indicators](en14399-9-2018-direct-tension-indicators.json) | `direct-tension-indicator` | `--size M20 --property-designation H10 --protrusion-count 6 --protrusion-height-mm 1.2` |
| [EN 14399-9:2018 bolt and nut face washers](en14399-9-2018-face-washers.json) | `dti-face-washer` | `--size "M20 HB"` or `--size "M20 HN"` |
| [EN 14399-7:2018 slotted countersunk HR bolts](en14399-7-2018-hr-countersunk-bolts.json) | `hr-countersunk-bolt` | `--size M16 --length-mm 80 --grade 10.9` |
| [EN 14399-8:2018 HV hexagon fit bolts](en14399-8-2018-hv-fit-bolts.json) | `hv-fit-bolt` | `--size M16 --length-mm 80` |
| [EN 14399-10:2018 TCB HRC cup-head bolts](en14399-10-2018-tcb-hrc-cup-head-bolts.json) | `hrc-cup-head-bolt` | `--size M16 --length-mm 80 --state pre-installation` or `--size M16 --length-mm 80 --state installed` |
| [ISO 3601-1:2012 Class B O-rings](iso3601-1-2012-class-b-o-rings.json) | `o-ring` | `--size 125B` |
| [ISO 3601-1:2012 Class A O-rings](iso3601-1-2012-class-a-o-rings.json) | `o-ring` | `--size 125A` |
| [ISO 3601-1:2012 aerospace O-rings](iso3601-1-2012-aerospace-o-rings.json) | `o-ring` | `--size B0250` |
| [SKF HMS5 and HMSA10 radial shaft seals](skf-hms5-hmsa10-radial-shaft-seals.json) | `radial-shaft-seal` | `--size 40x62x8 --design HMSA10 --compound RG` or `--size 50x80x10 --design HMS5 --compound V` |
| [ISO 606:2015 SKF B-series roller chains](iso606-2015-skf-b-series-roller-chains.json) | `roller-chain` | `--size 08B-1 --links 3 --start-link outer` or `--size 16B-2 --links 5` |
| [ISO 606:2015 B-series sprockets](iso606-2015-skf-b-series-roller-chains.json) | `roller-chain-sprocket` | `--size 08B-1 --teeth 19 --bore-mm 20`, or `--size 16B-2 --teeth 24 --bore-mm 0` for a blank |
| [ISO 4183:1995 classical and narrow V-belt pulleys](iso4183-1995-v-belt-pulleys.json) | `v-belt-pulley` | `--size SPA --datum-diameter-mm 125 --grooves 3 --bore-mm 24` |
| [ISO 9982:2021 industrial V-ribbed pulleys](iso9982-2021-v-ribbed-pulleys.json) | `v-ribbed-pulley` | `--size PK --effective-diameter-mm 80 --grooves 6 --bore-mm 20` |
| [ISO 9982:2021 industrial V-ribbed belts](iso9982-2021-v-ribbed-belts.json) | `v-ribbed-belt` | `--size PK --effective-length-mm 800 --ribs 6 --mounted-diameter-mm 80` or omit the mounted diameter for a circular loop |
| [ISO 10243:2019 light die springs](iso10243-2019-light-die-springs.json) | `die-spring` | `--size '10 x 5' --length-mm 32` for the fit envelope or add `--coil 9.2 1.7 1.1 8` for an illustrative coil |
| ISO 10243:2019 [medium](iso10243-2019-medium-die-springs.json), [strong](iso10243-2019-strong-die-springs.json) and [extra-strong](iso10243-2019-extra-strong-die-springs.json) die springs | `die-spring` | Select the rate class with `--dimensions`, then use `--size '20 x 10' --length-mm 64 --installed-height-mm 50` |
| [ASME B16.5:2025 welding neck flanges](asme-b16.5-2025-welding-neck-flanges.json) | `welding-neck-flange` | `--size '4 Class 150'` or `--size '6 Class 900' --bore-mm 148.192` where the purchaser supplies the bore. Add `--facing FF` for a flat face or `--facing RTJ` for a listed ring joint. Add `--weld-end square` for unprepared stock. |
| [ASME B16.20:2023 Type R ring-joint gaskets](asme-b16.20-2023-type-r-ring-joint-gaskets.json) | `ring-joint-gasket` | `--size R-36 --section octagonal` or `--size R-36 --section oval` where the size table lists an oval section. |
| [ASME B16.20:2023 Type RX ring-joint gaskets](asme-b16.20-2023-type-rx-ring-joint-gaskets.json) | `ring-joint-gasket` | `--size RX-88`. The generator adds the axial passage on designations listed with a hole. |
| [ASME B16.20:2023 Type BX ring-joint gaskets](asme-b16.20-2023-type-bx-ring-joint-gaskets.json) | `ring-joint-gasket` | `--size BX-156 --corner-radius-fraction 0.10`. The permitted radius is 0.08 to 0.12 times the gasket height. |
| [ASME B16.20:2023 spiral-wound gaskets for B16.5](asme-b16.20-2023-b16.5-spiral-wound-gaskets.json) | `spiral-wound-gasket` | `--size '4 Class 150' --filler graphite` or `--size '4 Class 150' --filler graphite --inner-ring omit` where omission is permitted. |
| [ASME B16.20:2023 spiral-wound gaskets for B16.47](asme-b16.20-2023-b16.47-spiral-wound-gaskets.json) | `spiral-wound-gasket` | `--size '60 Class 600 Series B' --filler ptfe` or `--size '48 Class 900 Series A'`. |
| [ASME B16.20:2023 grooved metal gaskets for B16.5](asme-b16.20-2023-b16.5-grooved-metal-gaskets.json) | `grooved-metal-gasket` | `--size '4 Class 150' --covering graphite`. Set the core, covering, centering ring, pitch and depth with the corresponding `--*-mm` flags. |
| [ASME B16.20:2023 grooved metal gaskets for B16.47](asme-b16.20-2023-b16.47-grooved-metal-gaskets.json) | `grooved-metal-gasket` | `--size '60 Class 600 Series B' --groove-pitch-mm 0.9 --groove-depth-mm 0.25`. |
| [ISO 17396:2024 open-ended timing belts](iso17396-2024-open-timing-belts.json) | `open-timing-belt` | `--size AT5 --width-mm 16 --teeth 6 --layout double-staggered` or `--size T5 --width-mm 10 --length-mm 120`. |
| [ISO 13050:2022 profile G endless synchronous belts](iso13050-2022-profile-g-synchronous-belts.json) | `profile-g-belt` | `--size G8M --teeth 80 --width-mm 36` or `--size G14M --teeth 144 --width-mm 125`. |
| [ISO 13050:2022 profile G synchronous pulleys](iso13050-2022-profile-g-synchronous-pulleys.json) | `profile-g-pulley` | `--size G8M --teeth 34 --width-mm 36 --bore-mm 20`. Add `--flanges 2 --guide-flange-mm 95 2` to supply optional guide dimensions. |
| [ISO 13050:2022 profile H and DH endless synchronous belts](iso13050-2022-profile-h-synchronous-belts.json) | `profile-h-belt` | `--size H8M --teeth 80 --width-mm 30` or `--size DH8M --teeth 80 --width-mm 50`. |
| [ISO 19347:2015 imperial-pitch trapezoidal synchronous belts](iso19347-2015-trapezoidal-synchronous-belts.json) | `imperial-timing-belt` | `--size L --teeth 80 --width-mm 19.1` or `--size H --teeth 66 --width-mm 38.1 --layout double-staggered`. The receipt gives the published length tolerance when the pitch count matches a checked ISO table entry. |
| [ISO 19347:2015 imperial-pitch synchronous pulleys](iso19347-2015-synchronous-pulleys.json) | `imperial-timing-pulley` | `--size L --teeth 32 --width-mm 19.1 --bore-mm 20`. Add `--flanges 2 --guide-flange-mm 103 1.5` for two flat guides. Add `--groove involute` to generate the Table 9 rack envelope. |
| [ASME B16.5:2025 slip-on welding flanges](asme-b16.5-2025-slip-on-flanges.json) | `slip-on-flange` | `--size '4 Class 150'` or `--size '12 Class 600' --facing RTJ --hub-taper-deg 7`. The bore defaults to the table minimum. |
| [ASME B16.5:2025 socket-welding flanges](asme-b16.5-2025-socket-welding-flanges.json) | `socket-welding-flange` | `--size '2 Class 150'` or `--size '2 Class 600' --bore-mm 52.6 --socket-mm 61.9 --facing RTJ`. The higher-class tables leave the through bore to the purchaser. |
| [ASME B16.5:2025 lapped joint flanges](asme-b16.5-2025-lapped-joint-flanges.json) | `lapped-joint-flange` | `--size '4 Class 150'` or `--size '12 Class 600' --hub-taper-deg 7`. The generator applies the tabulated corner radius to the flat bearing face. |
| [ASME B16.9:2024 lap joint stub ends](asme-b16.9-2024-lap-joint-stub-ends.json) | `lap-joint-stub-end` | `--size 4 --pattern short --wall-mm 6.02` or `--size 12 --pattern long --wall-mm 10.31 --length-mm 270`. |
| [ISO 53 and ISO 54 external spur gears](iso53-1998-iso54-1996-external-spur-gears.json) | `spur-gear` | `--size A --module-mm 2 --teeth 32 --face-width-mm 16 --bore-mm 15`. Select basic rack A through D and optionally set `--profile-shift` or `--tooth-thinning-mm`. |
| [ISO 53 and ISO 54 straight gear racks](iso53-1998-iso54-1996-straight-gear-racks.json) | `straight-gear-rack` | `--size A --module-mm 2 --teeth 20 --face-width-mm 16 --backing-mm 10`. Use `--length-mm` in place of `--teeth` for a partial cut and `--tooth-phase` to shift the teeth relative to the cut. |
| [SKF ANSI roller and bush chains](iso606-2015-skf-ansi-series-chains.json) | `roller-chain`, `roller-chain-sprocket` | `--size 40-2 --links 3 --start-link inner` for a chain, or `--size 08A-2 --teeth 19 --bore-mm 20` for its sprocket. Both ISO and ANSI designations resolve to the same data. The selected minimum tooth gap also needs a positive tip land. |
| [ISO 22883:2004 castor top plates](iso22883-2004-castor-top-plates.json) | `castor-top-plate` | `--size R44 --thickness-mm 8 --bolt-mm 12 --wheel-mm 200 --corner-radius-mm 4`. Add `--slot-span-mm` for slots measured between their end centres. |
| [ISO 22883:2004 solid castor stems](iso22883-2004-solid-castor-stems.json) | `castor-solid-stem` | `--size 200 --stem-mm 27 --length-mm 45 --collar-mm 52 6 --cross-hole plain`. Select `threaded` for the M8 minor-diameter envelope or `none` for a plain stem. |
| [ISO 22884:2004 castor top plates](iso22884-2004-castor-top-plates.json) | `castor-top-plate` | `--size R53 --thickness-mm 12 --bolt-mm 16 --slot-span-mm 16 --corner-radius-mm 6`. |
| [ISO 22884:2004 industrial castor wheels](iso22884-2004-industrial-castor-wheels.json) | `industrial-castor-wheel` | `--size 200 --hub-width-mm 75 --axle-mm 25`. Choose actual dimensions within the tabulated tolerances and set the tread and hub body dimensions as needed. |
| [ISO 22884:2004 complete castors](iso22884-2004-castor-top-plates.json) | `industrial-castor` | `--size R53 --wheel-dimensions data/component-recipes/iso22884-2004-industrial-castor-wheels.json --wheel-mm 200 --hub-width-mm 75 --axle-mm 25 --mode swivel --offset-mm 60 --overall-height-mm 235`. Choose fixed or swivel construction, mounting bolts or slots, and the installation and fork dimensions. |
| [DIN 580:2024-05 lifting eye bolts](din580-2024-05-lifting-eye-bolts.json) | `lifting-eye-bolt` | `--size M16`. Supports 25 designations from M6 to M100x6. Set the shank and under-collar relief dimensions within the tabulated range. The thread uses a smooth nominal envelope. |
| [DIN 582:2024-05 lifting eye nuts](din582-2024-05-lifting-eye-nuts.json) | `lifting-eye-nut` | `--size M16`. Supports 25 designations from M6 to M100x6. The axial mounting bore opens into the eye and can use the basic minor diameter or the nominal major diameter. |
| [ISO 3266:2010 + Amd 1:2015 grade 4 eyebolts](iso3266-2010-grade-4-eye-bolts.json) | `forged-eye-bolt` | `--size M20`. Supports 17 thread sizes from M8 to M100x6. Set the eye opening, round section, collar and run-out radius within the dimensional limits. |
| [ISO 2415:2022 dee shackles](iso2415-2022-shackles.json) | `dee-shackle` | `--size 16`. The designation selects a table row by its typical body diameter in millimetres. Set the body and pin diameters, eye spacing, inside length and clearance bore to generate the required size. Choose `--pin-type V`, `W`, `X` or `Y`. The default is Type W. |
| [ISO 2415:2022 bow shackles](iso2415-2022-shackles.json) | `bow-shackle` | `--size 16`. Uses the same dimensional table and four pin types as the dee shackle. Set `--bow-radius-mm` and `--inside-length-mm` to change the crown and preserve room for the transition into the eyes. |
| [DIN 1480:2005-09 open turnbuckle bodies](din1480-2005-09-turnbuckle-bodies.json) | `open-turnbuckle-body` | `--size M16`. Set the length, frame and window widths within their dimensional limits, and select the end diameters, rail depth and thread engagement. The bore envelopes carry left-hand and right-hand thread designations. |
| [DIN 1478:2005-09 closed turnbuckle bodies](din1478-2005-09-turnbuckle-bodies.json) | `closed-turnbuckle-body` | `--size M20`. Generates the tube and round-bar forms, with two thread envelopes, 120° entries, a centre wrench hole and two inspection holes. |
| [DIN 1479:2005-09 hexagon turnbuckle bodies](din1479-2005-09-hexagon-turnbuckle-bodies.json) | `hex-turnbuckle-body` | `--size M20`. Generates overlapping smooth thread envelopes through M16 and a central recess from M20. Includes two inspection holes and the left-hand groove. |
| [DIN 34828 weld-on turnbuckle studs](din34828-2026-08-turnbuckle-weld-studs.json) | `turnbuckle-weld-stud` | `--size M20 --hand left --thread-geometry helical`. Covers M6 through M56. The default uses a smooth envelope. Helical output uses the rounded-root basic profile, with the nominal major diameter and pitch. The dimension reference is DIN 34828:2005-09 with the 2026-08 publisher revision notice. |
| [ISO 13918:2017 Type PD arc studs](iso13918-2017-partially-threaded-pd-studs.json) | `partially-threaded-arc-stud` | `--size M12 --length-mm 50 --state after`. Covers 90 Table 5 combinations through M24. Use `--state before` for the stock tip, or supply `--thread-length-mm` for an agreed custom length. |
| [ISO 13918:2017 Type FD arc studs](iso13918-2017-fully-threaded-fd-studs.json) | `fully-threaded-arc-stud` | `--size M10 --length-mm 40 --state after`. Covers the six Table 3 size ranges through M20. Choose the stock tip with `--state before` or the installed geometry with a guidance collar. |
| [ISO 13918:2017 Type MD arc studs](iso13918-2017-virtually-fully-threaded-md-studs.json) | `virtually-threaded-arc-stud` | `--size M12 --length-mm 40 --state after`. Covers the five Table 4 size ranges through M16, with a reduced cylindrical neck between the weld end and thread envelope. |
| [ISO 13918:2017 Type RD arc studs](iso13918-2017-reduced-shaft-rd-studs.json) | `reduced-shaft-arc-stud` | `--size M16 --length-mm 50 --state before`. Covers seven sizes through M24. Add `--shallow-ferrule` for the alternative Table 6 shaft length at M16, M20 or M24. |
| [ISO 13918:2017 Type UD arc studs](iso13918-2017-unthreaded-ud-studs.json) | `unthreaded-arc-stud` | `--size 12 --length-mm 60 --state after`. Covers the six shaft diameters in Table 7. Specify an actual shaft diameter within tolerance, the stock tip or the installed collar. |
| [ISO 13918:2017 Type ID arc studs](iso13918-2017-internally-threaded-id-studs.json) | `internally-threaded-arc-stud` | `--size 12xM8 --length-mm 25 --state after`. Select the shaft diameter and thread together. Choose a basic minor or nominal major blind bore, and the stock or installed configuration. |
| [EN 13411-1 formed wire-rope thimbles](en13411-1-2002-a1-2008-wire-rope-thimbles.json) | `wire-rope-thimble` | `--size 16 --end pointed`. Accepts 8–60 mm nominal rope diameters, pointed or truncated ends, and overrides for the clear eye, groove, wall and joint. |
| [EN 13411-9 solid wire-rope thimbles](en13411-9-2021-solid-wire-rope-thimbles.json) | `solid-wire-rope-thimble` | `--size 20 --rotation-resistant-rope`. The size is the nominal rope diameter. Override the outline, groove and pin bore dimensions. The optional switch applies the Annex A outside-width guidance for rotation-resistant ropes. |
| [EN 13411-3 unpressed oval wire-rope ferrules](en13411-3-2022-oval-wire-rope-ferrules.json) | `oval-wire-rope-ferrule` | `--size 20`. Select one of 34 tabulated ferrule codes. Override the two bore dimensions, uniform wall thickness and blank length within the table limits. |
| [EN 13411-5 design 1 U-bolt wire-rope grips](en13411-5-2003-a1-2008-design-1-wire-rope-grips.json) | `wire-rope-grip` | `--size 12`. Select one of 13 Annex A grip sizes and optionally set the bridge base above the leg tips. Each IFC contains the U-bolt, bridge and two collar nuts. |
| [DIN 3015-1 standard-series tube clamp bodies](din3015-1-1999-standard-series-tube-clamp-bodies.json) | `standard-tube-clamp-body` | `--size 3x20 --surface profiled`. Select the DIN group and tube diameter together. The STAUFF geometry schedule includes smooth and profiled options. The IFC contains both clamp halves. |
| [DIN 3015-2 heavy-series tube clamp bodies](din3015-2-1999-heavy-series-tube-clamp-bodies.json) | `heavy-tube-clamp-body` | `--size 5x76.1 --surface profiled`. Select a polymer body by DIN group and tube diameter. The geometry schedule covers profiled groups 1–10 and smooth groups 1–4. |
| [DIN 3015-3 twin-series tube clamp bodies](din3015-3-1999-twin-series-tube-clamp-bodies.json) | `twin-tube-clamp-body` | `--size 3x20 --surface profiled`. Both saddles default to the selected tube size. Use `--second-diameter-mm` for another listed diameter in the same DIN group. |
| [DIN 3017-1 Form A worm-drive hose clamps](din3017-1-2021-form-a-hose-clamps.json) | `worm-hose-clamp` | `--size 20-32x9 --installed-diameter-mm 26`. Select the clamping range and band width together. Override band thickness and screw head width within the table limits. |
| [ASME B16.3 Class 150 malleable iron threaded elbows](asme-b16.3-2021-class-150-threaded-elbows.json) | `malleable-threaded-elbow` | `--size 1 --angle-deg 90 --bore-mode pitch`. Generate the listed 45° and 90° equal-end elbows with a smooth minor, pitch or major NPT envelope. |
| [ASME B16.3 Class 150 malleable iron threaded tees and crosses](asme-b16.3-2021-class-150-threaded-elbows.json) | `malleable-threaded-junction` | `--size 1 --form tee --bore-mode pitch`. Use the shared Table 7.1-1 recipe for the equal-end tee or cross. |
| [ASME B16.3 Class 150 cast threaded couplings](asme-b16.3-2021-class-150-cast-threaded-couplings.json) | `malleable-threaded-coupling` | `--size 1 --reduced-size 3/4`. Omit the second size for a straight coupling. Override the fitting length within the inspection tolerance and choose a smooth minor, pitch or major NPT envelope. |
| [ASME B16.3 Class 150 cast threaded caps](asme-b16.3-2021-class-150-cast-threaded-caps.json) | `malleable-threaded-cap` | `--size 1 --top rounded --interior recessed`. Choose a rounded or listed flat top, a recessed or plain blind interior and a smooth NPT envelope. |
| [ASME B16.14 square-head pipe plugs](asme-b16.14-2024-square-head-pipe-plugs.json) | `square-pipe-plug` | `--size 1 --form solid`. Select a solid or supported cored plug. Override the square height and thread length above the tabulated minima and choose a smooth NPT envelope. |
| [ASME B16.14 bar-head and slotted-head pipe plugs](asme-b16.14-2024-bar-and-slotted-head-pipe-plugs.json) | `lug-pipe-plug` | `--size 4 --form slotted`. Choose square lugs or circular quadrant lugs, with optional lug height, gap and thread length. |
| [ASME B16.14 countersunk pipe plugs](asme-b16.14-2024-countersunk-pipe-plugs.json) | `countersunk-pipe-plug` | `--size 1 --drive hex`. Select a listed square or hex socket. Override the length and socket depth while preserving the blind floor. |
| [ASME B16.14 reducing pipe bushings](asme-b16.14-2024-reducing-pipe-bushings.json) | `reducing-pipe-bushing` | `--size 1x1/2 --head hex`. Select one of 75 reduction pairs and a hexagon or octagon head. Choose smooth NPT envelopes and override thread lengths or head height above the tabulated minima. |
| [ASME B16.14 straight-thread pipe locknuts](asme-b16.14-2024-straight-thread-pipe-locknuts.json) | `pipe-locknut` | `--size 1 --head hex --bore-mode pitch`. Choose a listed wrench head, material and stock form. The packing recess opens into a straight NPSL bore envelope. |

Use the generator's `--help` for the other component families and supply the reviewed data for the required standard or manufacturer series. A dataset contains a `standard` identifier and a `sizes` object keyed by designation. The generator prints a JSON receipt with the resolved dimensions, modeled features, source and free-space measurements. Save the receipt alongside the IFC when you need to repeat or check the export.

The length lists show the commercial ranges. ISO 8734 accepts lengths above 100 mm and ISO 8751 above 120 mm in 20 mm increments. ISO 2338, ISO 2339, ISO 2340, ISO 2341, ISO 8733, ISO 8735, ISO 8736, ISO 8748, ISO 8750, ISO 8752 and ISO 13337 also accept lengths above 200 mm in 20 mm increments. ISO 8737 accepts lengths above 400 mm in 40 mm increments.

The recipes identify their drawing revisions. The plan links the superseding standards and describes the simplified geometry of each model. [Implementation and verification plan](../../STANDARD-COMPONENTS-PLAN.md)
