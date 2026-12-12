# Standard component library implementation plan

## Catalogue and generator scope

Index one representative per component family. Choose a representative designation from the reviewed data. Generate size, length, head, drive, material and installation-state options through the family recipe. Add a representative when a component has its own function or mating interface, such as a tapered roller bearing, a flanged bushing or an I-section. Reuse an existing entry when it represents the family and meets the evidence and delivery requirements.

The generator covers the supported size series. Diameter, length, pitch and other size options are inputs. Changing a length or diameter within the same type leaves the catalogue entry count unchanged. A catalogue companion links to the generator and shows the exact command for its representative component.

## Local free-space requirement

Maintain at least 20 GB (20,000,000,000 available bytes) on each filesystem used for model output or scratch files. Before every new model, check both locations and reserve room for that model's writes above the floor. Keep scratch files on a filesystem that passes the check. Check again after generation and stop the batch if the next model cannot fit while preserving the floor. Apply the same rule to qualification fixtures. Report the checked paths and available space with the generation result.

## 1. Inventory catalogue entries and locate sources

1. Search the local catalogue for the families in section 4. Record existing IDs, represented geometry, source references and candidates for reuse. Check the existing standard fastener workflow and its source data before creating new tooling.
2. Locate primary sources. The publisher portals below are starting points for research.

   | Source | Subject |
   | --- | --- |
   | [ISO](https://www.iso.org/standards.html) and [AFNOR](https://www.boutique.afnor.org/) | Metric threads, fasteners, pins and bearings. French and European standards for steel, aluminium, timber and construction products. |
   | [ASME](https://www.asme.org/codes-standards) | Inch threads and inch-series fasteners and pins. |
   | [SAE International](https://www.sae.org/standards) and [Aerospace Industries Association](https://www.aia-aerospace.org/) | SAE aerospace and NAS component definitions. |
   | [DLA ASSIST Quick Search](https://quicksearch.dla.mil/) | US military and federal standard drawings, specifications and supersession records. |
   | Original manufacturer engineering drawings and section tables | Dimensions tied to a manufacturer series, including bearing internals, linear guide interfaces and aluminium T-slot sections. |

3. For each family, record the governing edition, table or drawing location, units, datums, dimensional limits, supported designations and allowed parameter combinations. Identify which features are defined by the standard and which require a separate drawing. Check terms for redistribution of dimension data, CAD assets and accompanying material before preparing a public draft.
4. Finish the source record for the first family before writing its generator. Carry out the same source check at the start of each later family. The output is a source inventory and a defined, verifiable set of supported designations.

## 2. Qualify the headless modeling workflow

1. Use the 3dmodeling Sculta workflow and the Sculta IFC plugin. Pin the tool revisions and accept executable paths through caller configuration so the catalogue generator can run outside the development machine.
2. Generate a Sculta script and run the plugin headlessly to export IFC. Reopen the result in an independent reader. Check units, dimensions, topology and representation. Qualify a solid CAD export separately for use cases requiring analytic solid geometry.
3. Record the invocation, tool revisions and measured checks. The output is a repeatable, headless generation and readback command.

## 3. Implement the generator interface

1. Implement a command that lists supported families and options, then generates a requested component directly to a caller-specified path. Accept the family, standard edition or series, and only the parameters applicable to that family. Use explicit units for dimensional inputs.
2. Keep sourced size data separate from geometry procedures. Resolve and validate the parameter combination before launching Sculta. Use a standard designation to derive features fixed by the standard. Use free dimensions where the source allows them, such as cut length for a stock section.
3. Record the resolved dimensions, units, source references, geometry detail and tool revisions alongside the output. Describe simplified features explicitly, such as a smooth thread envelope with pitch in metadata or a bearing with standardized mounting dimensions.
4. Verify the command through its public entry point with valid and invalid inputs. Check that failing validation or export leaves no partial CAD output. The output is callable code with reproducible commands.

## 4. Implement component families in this order

Complete one family before starting the next. Within each family, review the source, implement the supported series, verify the generated geometry, and prepare representative catalogue entries.

| Order | Families and types | Generator inputs and checks |
| --- | --- | --- |
| 4.1 | External hex bolts and screws, hex nuts and plain washers | Thread designation, bolt or screw length and washer series. Check length datums, across-flats dimensions, thread envelope, thicknesses and mating clearances. Start with metric series and add inch series from ASME sources. |
| 4.2 | Socket-head cap, countersunk, button-head, pan-head and set screws, studs and threaded rod. Flange, prevailing-torque and castellated nuts. Large-series, hardened and locking washers. | Product and drive designation, diameter and length. Check head form, recess geometry, length datum and threaded length. Include slot, cross recess, hex socket and internal hexalobular variants where sourced. |
| 4.3 | Cylindrical dowel, taper, clevis, slotted and coiled spring, and split pins. Parallel and Woodruff keys. Internal and external retaining rings. | Series, diameter or section, and length. Check tapers, slots, cross holes and mating grooves or keyways where defined. |
| 4.4 | Bearing balls, cylindrical rollers, needle rollers and tapered rollers. Deep-groove, angular-contact, thrust, cylindrical-roller, needle-roller and tapered-roller bearings. Pillow-block and flanged bearing units, plain and flanged bushes, track rollers, linear bearings and guides, fluid-power O-rings, radial shaft lip seals, transmission roller chains, matching sprockets, belt pulleys, spur gears and straight racks. | Nominal size or series designation. Check rolling-element geometry and mounting dimensions. Use original drawings for any detailed internals or rail and carriage geometry. |
| 4.5 | Round, square, hexagonal and flat bar. Round, square and rectangular tube. Steel angles, channels, tees, I and H sections. Aluminium angles, channels, tees, tubes and documented T-slot profiles. Electrical mounting rails. Sawn and planed rectangular timber, rectangular glulam, laminated veneer lumber and cross-laminated timber panels. Steel pipe flanges, gaskets, butt-weld fittings and socket-weld fittings. | Section designation and cut length or pipe size and pressure class. Check walls, voids, radii, width, depth and cross-sectional area where sourced. |
| 4.6 | Smooth and ring-shank nails, construction staples, wood screws, coach screws, anchor rods, structural bolting assemblies, reinforcement bars and welded fabric. | Product designation, size and length. Check heads, points, anchorage, engagement lengths and represented bar geometry. |
| 4.7 | Solid and blind rivets, aerospace bolts and screws, close-tolerance pins and bolts, washers, self-locking nuts and nutplates. | Full part designation and allowed grip or length. Check hole interfaces, head and shank dimensions, and designation-coded material and finish. |

## 5. Verify and deliver each family

1. Validate every supported designation against the source data. Reopen representative exports at the ends of the supported range and at geometry rule transitions. Test that changing the length of a length-controlled component changes the intended feature and preserves its other defining dimensions.
2. Prepare a catalogue intake draft with its affected catalogue IDs, evidence and checks. Package each representative CAD file, Markdown companion and available preview assets according to [CONTRIBUTING.md](CONTRIBUTING.md). Use one file for identical asset bytes and keep source-project paths out of portable code and catalogue records.
3. Run the catalogue build and sync checks. Verify the representative entries in SQLite and DuckDB, check the exact raw asset paths, and confirm the generated site contains zero CAD or image copies. Keep final ID assignment and publication with the maintainer.

## Execution log

### Integrate standard components into the main catalogue

The main catalogue includes 274 new standard component records and generated IFCs on six existing records. Existing CAD downloads and IDs are preserved. Each generated model has a companion and an isometric preview stored in its catalogue package. Companions use checked-in recipes and the headless Sculta IFC exporter on the caller's path. The `standard-component` tag finds all 280 records in both main search indexes.

### Item 1. Catalogue and source inventory in progress

Local catalogue searches on 2026-12-11 found these starting references:

| Family | Reference | Use in the implementation |
| --- | --- | --- |
| External hex screws | `iso-4017-m6x20` and `c137-iso-4017-m4x25-screw-proposed-class-8-8` | Compare existing nominal models before choosing one representative. The c137 companion identifies ISO 4017:2022 tables 1 and 2, the bearing-face datum and the nominal shaft representation. |
| Countersunk screws | `c126-iso-10642-m12x70-screw-proposed-class-10-9` and `c160-iso-10642-m8x20-inner-retainer-screw` | Check reuse when implementing the countersunk family. |
| Bearings | `c122-skf-sy-25-tf-mounting-reference` and `c123-skf-sy-30-tf-mounting-reference` | Existing manufacturer-series mounting references. Keep their source scope when comparing bearing geometry. |
| Profiles | `fixture-tube` and `model-93` | Existing rectangular-tube cross-section fixture and manufacturer aluminium profile. Review the evidence before reusing either model. |

The existing 3dmodeling ISO 4017 procedure defines checks for pitch, allowable length, head height, across flats and across corners. It provides a validation reference for the Sculta generator. The catalogue companion provides a source locator for checking the dimensional tables. Complete the first family source record by reviewing those tables, obtaining the allowed series and recording the redistribution terms.

The first delivery has four primary standard locators:

| Component | Primary source | Evidence for implementation |
| --- | --- | --- |
| Hexagon head screw | [ISO 4017:2022](https://www.iso.org/standard/72585.html), [preview with dimension tables](https://cdn.standards.iteh.ai/samples/72585/1179998ddd594550a909d6e13c416f3e/ISO-4017-2022.pdf) | Figure 1 defines the geometry convention. Grade, size and length depend on the dimension tables. The permitted lengths use stepped boundaries in the table layout. Read those boundaries from the page image, since extracted text loses them. |
| Hexagon head bolt | [ISO 4014:2022](https://www.iso.org/standard/72579.html) | Obtain the length and threaded-length rules for the supported grade and size series. |
| Regular hexagon nut | [ISO 4032:2023](https://www.iso.org/standard/75016.html) | Style 1. Obtain the thread, height and wrench dimensions for the supported series. |
| Normal-series plain washer | [ISO 7089:2000](https://www.iso.org/standard/13666.html) | Obtain bore, outside diameter and thickness. Existing catalogue companions C144, C146 and C147 provide product-specific comparison evidence. |

[ISO's copyright and licensing terms](https://www.iso.org/copyright.html) govern reproduction of its publications. Keep the public generator interface separate from the input dimension data so a user can supply a lawfully obtained dataset. Review redistribution terms before including a sourced table in a catalogue draft.

The ISO 4017 preview was downloaded to the ignored local research directory and tables 1 and 2 were reviewed visually. Selected combinations from those tables serve as local regression inputs for the first generator. [FreeCAD Fasteners Workbench](https://github.com/shaise/FreeCAD_FastenersWB) is a candidate for reusable dimension data. Check file-level provenance and compare its supported combinations against the applicable ISO edition before adopting any rows.

### Item 2. Headless toolchain qualified on the plate fixture

- Built Sculta IFC add-on revision `5b075d0280682400b69322c868c58f74aacca20e` with Sculta revision `00e82449f6bc806a746f0d839e329c84250fed1c`. Both source checkouts were preserved. The build, Cargo cache, and export scratch directory are inside the ignored project work directory.
- IfcOpenShell 0.9.0 read the IFC4X3_ADD2 output in millimetres. It measured a closed 40 × 24 × 6 mm plate mesh with an 8 mm through-bore and a closed 11 × 7 × 3 mm marker mesh at Z = 13 mm.
- CadQuery 2.8.0 reopened the separate Sculta STEP export as two valid solids. The plate bore reopened as one cylindrical surface. This STEP check covers the plate fixture.
- Available space on the shared destination and scratch filesystem was 33.12 GB before and after each fixture export. The separate `/tmp` mount had 16.39 GB available, so the build and exports used a project-local scratch directory.

### Items 3 and 4.1. First generator working with local validation data

`scripts/generate-component.py` currently supports a nominal hexagon head screw envelope with a smooth shaft. It runs on Linux, stages the IFC on the destination filesystem, and prints resolved dimensions and free-space measurements as JSON. It checks free space before export, caps the export file size, and uses an atomic link to publish a completed IFC without overwriting an existing file.

```sh
python scripts/generate-component.py --dimensions reviewed-iso4017.json list
python scripts/generate-component.py --dimensions reviewed-iso4017.json hex-screw \
  --size M6 --length-mm 30 --sculta-ifc sculta-ifc --out example.ifc
```

The dimension JSON has a top-level `standard` value of `ISO 4017:2022` and a `sizes` object keyed by thread designation. Each size record supplies `grade`, `source`, `diameter_mm`, `pitch_mm`, `across_flats_mm`, `head_height_mm` and `lengths_mm`. The output is a fit envelope for assembly CAD. The source pitch is metadata, and the head, bearing face and thread-end details are simplified.

IfcOpenShell independently checked four generated IFC files across two diameters and two lengths per diameter. It verified closed meshes, bearing-face position, tip position, shaft diameter, head height and across flats. The first three cases also checked across corners. An unsupported length and a simulated free-space value of 19,999,999,999 bytes both stopped generation before an output file was created. A repeated output path was rejected and the existing file hash matched. All validation models are local.

The local intake draft proposes reviewing existing record `iso-4017-m6x20` as the single catalogue representative for this type. Its structure passed the repository intake check. Complete the dimension dataset, record its redistribution terms and check the representative entry's evidence before changing the catalogue.

An isolated catalogue build and sync passed for the existing snapshot. SQLite and DuckDB returned the same representative ID and tags. The generated catalogue used the exact raw asset paths and the sync output contained zero CAD or image copies.

### Items 4.1 and 4.2. Eleven local representative packages

| Component type | Designation | Generator command | Independent IFC readback |
| --- | --- | --- | --- |
| External hex screw | ISO 4017:2022 | `hex-screw` | Under-head length, shaft diameter, head height and flats |
| Part-threaded hex bolt | ISO 4014:2022 | `hex-bolt` | Under-head length, plain and threaded lengths, both shaft diameters and head flats |
| Regular hex nut | ISO 4032:2023 | `hex-nut` | Height, flats and minor-diameter bore |
| Normal-series plain washer | ISO 7089:2000 | `plain-washer` | Thickness, outside diameter and bore |
| Cylindrical socket cap screw | ISO 4762:2004 | `socket-cap-screw` | Head, hex recess, shaft and under-head length |
| Hex socket countersunk screw | ISO 10642:2019 | `countersunk-screw` | Overall length, physical head diameter, 90° cone and hex recess |
| Hex socket button screw | ISO 7380-1:2022 | `button-screw` | Dome profile, head height, hex recess and shaft |
| Flat-point set screw | ISO 4026:2003 | `flat-point-set-screw` | All 112 commercial size and length pairs, flat-point and drive-end chamfers, blind hex recess |
| Truncated cone-point set screw | ISO 4027:2003 | `cone-point-set-screw` | All 112 commercial size and length pairs, 90° or 120° point and drive chamfers, blind hex recess |
| Dog-point set screw | ISO 4028:2003 | `dog-point-set-screw` | All 106 commercial size and length pairs, short and long dog dimensions and optional projection within tolerance |
| Cup-point set screw | ISO 4029:2003 | `cup-point-set-screw` | All 112 commercial size and length pairs, 120° concave cup, lip diameter and blind hex recess |
| Form A threaded rod | DIN 976-1:2016-09 | `threaded-rod` | Overall length and nominal thread envelope diameter |
| Large-series plain washer | ISO 7093-1:2000 | `plain-washer` | Thickness, outside diameter and bore |
| Hexagon flange nut | ISO 4161:2012 | `hex-nut` | Total height, flange diameter and thickness, wrench flats and bore |

Each local package has one closed-mesh IFC, an isometric PNG, a companion with the regeneration command, a generation receipt and a checked intake draft. The local packages use validation datasets and remain in the ignored working directory, pending dataset provenance and redistribution review.

The generator also produced and independently checked an inch-series hex cap screw, finished hex nut and Type A narrow washer. The local inch cases use [ASME B18.2.1-2012](https://www.asme.org/codes-standards/find-codes-standards/b18-2-1-square-hex-heavy-hex-askew-head-bolts-hex-heavy-hex-hex-flange-lobed-head-lag-screws), [ASME B18.2.2-2022](https://www.asme.org/codes-standards/find-codes-standards/b18-2-2-nuts-general-applications-machine-screw-nuts-hex-square-hex-flange-coupling-nuts) and [ASME B18.21.1-2009](https://www.asme.org/codes-standards/find-codes-standards/b18-21-1-washers-helical-spring-lock-tooth-lock-plain-washers). For the inch cap screw, choose `hex-bolt --length-in`. Store the selected designations in `lengths_in` and use the inch designation as the key in `thread_length_mm`. Geometry values and IFC outputs use millimetres. Wrong-unit input was rejected before generation. The inch cases are validation files for the existing types.

Run `python scripts/generate-component.py --help` to see the supported commands and `python scripts/generate-component.py --dimensions FILE list` for the size designations available in a specific dataset. Geometry-specific fields appear alongside the size and source in each representative's generation receipt.

### Item 4.2 continuation. Type H pan-head screw

Generated one M5 × 20 mm pan-head screw for [ISO 7045:2011](https://www.iso.org/standard/57372.html). IfcOpenShell checked the closed mesh, bearing and shaft datums, 9.5 mm head diameter and cruciform cavity floor. The lofted cavity is a simplified type H drive representation. Gauge penetration under [ISO 4757:1983](https://www.iso.org/standard/10742.html) requires its own check. The local model, preview, companion and intake draft passed their package checks.

Continue with the remaining drive types, studs and nut and washer forms. The historical ISO 4026 generator needs its commercial size grid compared with the [ISO 4026:2026](https://www.iso.org/standard/88194.html) edition.

The ISO 10642:2026 recipe covers 121 size and length pairs from M2 to M20, including 39 partially threaded combinations with an optional fully threaded form. The 2026 dimensional cross-reference confirms the head and socket values from 2019. The 2026 foreword identifies corrections to the head configuration drawing, head-height datum and thread runout notes. The stepped length grid and partial-thread boundaries follow 2019 Tables 1 and 2. The nominal assembly geometry includes the clipped head rim, the 90° cone, the tangent neck fillet and the 3-pitch maximum thread approach for fully threaded screws. The existing catalogue representative records its 2019 source. [ISO 10642:2026](https://www.iso.org/standard/90795.html) · [2026 Foreword](https://cdn.standards.iteh.ai/samples/iso/iso-10642-2026/963ae79e6892488fb4214c7c14758051/iso-10642-2026.pdf#page=4) · [2019 length grids](https://www.normsplash.com/FreeDownload/134855393/DIN-EN-ISO-10642-2020-en.PDF#page=13)

The full ISO 4026:2003 commercial grid is now available in the tracked recipe. Figure 1 places the 120° short or 90° regular included angle at the socket face and specifies the 45° flat-point chamfer below the thread root. The nominal thread envelope uses that 45° line through the simplified runout. The ISO 4026:2026 edition adds M30 steel and changes some small-size minimum point diameters. Its commercial length grid needs separate verification. The existing M6 × 12 draft illustrates this family. [ISO 4026:2003 Figures and tables](https://cdn.standards.iteh.ai/samples/36431/f53ced64ab1946679bd80f0a0e6cac63/ISO-4026-2003.pdf#page=6)

The ISO 4027:2003 recipe adds the truncated cone point as a generator option within the set screw family. Figure 1 specifies 120° for the shaded short sizes and 90° otherwise above the thread root. The simplified cone continues to the tabulated maximum truncation diameter. The 2026 edition adds M30 and defines new tolerances for the truncation. [ISO 4027:2003 Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/36430/0ce2e4a525564ef8b225669700643455/ISO-4027-2003.pdf#page=6) · [ISO 4027:2026](https://www.iso.org/standard/88195.html)

The ISO 4028:2003 recipe measures overall length through the end of the dog point. The shaded short-length cells select the short projection and shallower socket. Users can select either projection limit or a value between them. The small dog-edge radii are unspecified and represented by sharp edges. The dog point is generated on demand within the same catalogue family. [ISO 4028:2003 Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/36432/747ac323337a46f7a02c6211e6675ce6/ISO-4028-2003.pdf#page=6)

The ISO 4029:2003 cup uses the Figure 1 nominal 120° included angle and the Table 1 maximum rim diameter. The resulting recess is concave and opens at the overall length datum. The outer 45° chamfer continues through the smooth nominal thread envelope. The cup point is generated on demand within the same catalogue family. [ISO 4029:2003 Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/36433/032b959384a34a56ae44e6845922430d/ISO-4029-2003.pdf#page=6)

### Item 4.2 continuation. Slotted pan-head screw

Generated one M5 × 20 mm representative from [ISO 1580:2011](https://www.iso.org/standard/57369.html). IFC readback passed for closed geometry, the 9.5 mm diameter and 3 mm head height, and the 1.30 mm wide by 1.20 mm deep slot. The slot width is a selected value within the published limits. The representative and intake draft are local.

### Item 4.2 continuation. Hexalobular pan-head screw

Generated one M5 × 20 mm representative from [ISO 14583:2011](https://www.iso.org/standard/56457.html). The No. 25 socket uses alternating tangent arcs between the 4.50 mm and 3.25 mm diameters in [ISO 10664:2014](https://www.iso.org/standard/63207.html). Readback confirmed the diameters, six lobes, closed geometry and shaft length. The 1.85 mm geometric cavity depth uses the crown apex as its datum. The catalogue draft records that geometry convention. The gauge check remains separate.

### Item 4.2 continuation. Double-end stud

Generated one M8 × 40 mm [DIN 938:2012-12](https://www.dinmedia.de/en/standard/din-938/165944518) stud. IFC readback confirmed 8 mm metal-end engagement, 18 mm plain shank, 22 mm nut-end thread region and 48 mm overall length. The smooth ends represent the basic pitch diameter. The dimension data use the historical series supported by the available technical drawing. The current [DIN 938:2025-08](https://www.dinmedia.de/en/standard/din-938/392482848) edition requires its own series check.

### Item 4.2 continuation. Castle nut

Generated one M12 [DIN 935-1:2013-08](https://www.dinmedia.de/en/standard/din-935-1/179665200) representative with six 3.50 mm slots, a 16 mm cylindrical crown and a 15 mm overall height. IFC readback verified all three opposing slot pairs, geometry closure and the 18 mm wrench interface. The package and intake draft passed their local checks.

### Item 4.2 continuation. Thin prevailing-torque nut with insert

Generated one M8 [ISO 10511:2025](https://www.iso.org/standard/86036.html) envelope with a 13 mm wrench interface and a 6.76 mm total height. The nut and insert are separate closed bodies. Readback checked their nesting dimensions. The selected collar and insert diameters model the manufacturer-defined region and do not establish prevailing torque.

### Item 4.2 continuation. Long-tab locking washer

Generated one M8 flat blank from the historical [DIN 93:1974-07](https://www.dinmedia.de/en/standard/din-93/685547) series. Readback verified the 8.4 mm bore, 0.75 mm thickness, 22 mm circular body, 8 mm tab width, 20 mm bore-to-tip distance and 4 mm tangent root fillets. The package describes the blank before forming.

### Item 4.2 continuation. Extra-thick hardened washer

The released F436/F436M-24 circular washer recipe covers 24 inch designations from 1/4 to 4 in and 17 metric designations from M12 to M100. Select circular or clipped forms at any size and extra-thick circular at 20 inch sizes from 1/2 to 4 in. IFC readback passed for all 102 combinations. The single 1/2 in extra-thick draft retains its Ø27.0002 mm outside diameter, Ø13.4874 mm bore and 7.9375 mm thickness. The larger 2 1/4 in and M100 clipped forms use permitted larger blank diameters so the flats can meet the minimum edge distance. The geometry uses selected dimensions and smooth faces. [ASTM F436/F436M-24](https://store.astm.org/f0436_f0436m-24.html), [Inch and metric circular washer dimensional reference](https://www.pmaewgroup.com/pages/specifications/astm/astm-f436-f436m.html)

### Item 4.2 continuation. Type Z cross-recess pan-head screw

Generated one M5 × 20 mm type Z representative from [ISO 7045:2011](https://www.iso.org/standard/57372.html) with the [ISO 4757](https://www.iso.org/standard/10742.html) drive family recorded. IFC readback verified closed geometry and separate principal and diagonal relief floors. The selected cavity geometry is a simplified CAD representation. Its dimensions do not qualify a driver gauge.

### Item 4.3. Hardened parallel dowel pin

Generated one type A Ø6 × 30 mm representative from [ISO 8734:1997](https://www.iso.org/standard/20002.html). IFC readback verified the closed geometry, 6 mm nominal shank diameter, 30 mm end-to-end length, and 1.2 mm chamfers at 15° to the pin axis. The m6 tolerance designation is input metadata. The preview, regeneration companion and intake draft passed their local checks.

### Item 4.3 continuation. Taper pin

Generated one type A Ø6 × 30 mm [ISO 2339:1986](https://www.iso.org/standard/7174.html) representative. IFC readback measured the 30 mm tip-to-tip length, 0.8 mm crown allowances, 6.000 mm and 6.568 mm cone shoulder diameters, and a 1:50 diameter taper. Each crown uses a spherical envelope that joins its cone shoulder and end datum.

### Item 4.3 continuation. Headed clevis pin with split-pin hole

Generated one type B Ø8 × 40 mm [ISO 2341:1986](https://www.iso.org/standard/7178.html) representative. IFC readback verified a 40 mm under-head length, Ø14 × 3 mm head, and Ø2 mm through-hole 3.5 mm from the shank end. The mesh was closed around both hole openings. The generator also accepts a reviewed type A row for a pin without the split-pin hole.

Generated and verified one Type A Ø8 × 40 mm representative as well. The Type A model has the same head and shank dimensions and a closed mesh without a through-hole. Both types have separate local drafts because the split-pin interface differs.

### Item 4.3 continuation. Heavy slotted spring pin

Generated one nominal Ø6 × 30 mm representative from [ISO 8752:2009](https://www.iso.org/standard/40658.html). IFC readback checked the 6.40 mm free outside diameter, 1.20 mm main wall, selected 1.00 mm open slot, both lead-ins and closed material boundary. The generator represents the uninstalled geometry. Fit and spring response use the specified mating and material conditions.

### Item 4.3 continuation. Standard-duty coiled spring pin

Generated one nominal Ø6 × 30 mm [ISO 8750:2007](https://www.iso.org/standard/40660.html) representative. IFC readback checked the 6.40 mm free diameter, 5.85 mm trimmed lead-ins, and 0.50 mm strip thickness at the mid-length seam. The CAD uses a 2.25-turn spiral and selected 0.03 mm radial clearance between adjacent layers. The closed mesh represents free geometry.

### Item 4.3 continuation. Split pin

Generated one nominal 2 × 20 mm [ISO 1234:1997](https://www.iso.org/standard/20000.html) representative that pairs with the 2 mm clevis cross-hole geometry. IFC readback checked its 20 and 22 mm legs, 3.40 mm eye width, 4 mm eye setback, leg gap and closed mesh. The unformed CAD envelope uses a simplified constant-depth section.

### Item 4.3 continuation. Parallel keys

Generated one nominal 8 × 7 × 28 mm representative for each [DIN 6885-1:2021-11](https://www.dinmedia.de/en/standard/din-6885-1/346315269) form A, B and AB. IFC readback checked all rectangular dimensions, closure and the round, square or mixed ends for each form. The size records carry the 4.0 mm shaft and 3.3 mm hub nominal keyway depths. The models represent the nominal envelopes with square section edges.

### Item 4.3 continuation. Woodruff key

Generated one 5 × 6.5 mm [DIN 6888:2022-03](https://www.dinmedia.de/en/standard/din-6888/349192507) representative. IFC readback verified a closed mesh, 5 mm width, 6.5 mm height, Ø16 mm parent disk and 15.716 mm chord. The nominal row A keyway depths are 4.5 mm in the shaft and 2.2 mm in the hub.

### Item 4.3 continuation. External and internal retaining rings

Generated one 20 mm external [DIN 471:2011-04](https://www.dinmedia.de/en/standard/din-471/138166354) and one 20 mm internal [DIN 472:2017-06](https://www.dinmedia.de/en/standard/din-472/272887139) representative. Both IFC outputs reopened as closed meshes with two through-holes and an open gap. Readback checked the external ring's 18.5 mm free bore and 1.2 mm thickness and the internal ring's 21.5 mm free outside diameter and 1.0 mm thickness. Their size records include 19 × 1.30 mm shaft and 21 × 1.10 mm housing groove diameters and widths. The ear dimensions, rim eccentricity and free gaps are selected CAD geometry. Support for the 2026 editions requires a separate dataset check.

### Item 4.4 continuation. Fluid-power O-rings

Generate the 349 ISO 3601-1:2012 industrial Class B designations listed in Trelleborg Table 34. Use a nominal free-state torus and record the inside and cross-section diameter tolerances in the receipt. IFC readback verified closed ring topology and all three principal dimensions for every size. Keep one 125B draft with a Ø32.99 mm inside diameter, Ø2.62 mm section and Ø38.23 mm outside diameter. The geometry is independent of elastomer selection and gland compression. [ISO 3601-1:2012](https://www.iso.org/standard/58043.html), [Trelleborg Class B dimensional table](https://www.trelleborg.com/-/media/tss-media-repository/tss_website/pdf-and-other-literature/catalogs/o_ring_gb_en.pdf#page=80)

The industrial Class A recipe adds 349 tolerance selections using Trelleborg Table 37. Every Class A IFC passed readback and matches the nominal Class B geometry for its size code. The recipe preserves tabulated exceptions such as 102A, which uses a ±0.13 mm inside tolerance compared with ±0.12 mm on 102B. The catalogue retains the single 125B representative. [Trelleborg Class A dimensional table](https://www.trelleborg.com/-/media/tss-media-repository/tss_website/pdf-and-other-literature/catalogs/o_ring_gb_en.pdf#page=90)

The aerospace recipe covers all 359 codes in ISO 3601-1:2012 Tables 7–11, with cross-section diameters of 1.80, 2.65, 3.55, 5.30 and 7.00 mm. Use the complete size code, such as B0250 for a Ø25 mm bore and Ø2.65 mm section. Every IFC passed the closed topology and diameter checks. The recipe preserves ISO code availability and uses Parker Table 9-5 to corroborate inside diameter tolerances shown in shared table cells. The free-state O-ring family keeps its single 125B catalogue draft. [ISO 3601-1:2012](https://www.iso.org/standard/58043.html), [Parker ORD 5700 Table 9-5](https://www.parker.com/content/dam/Parker-com/Literature/O-Ring-Division-Literature/ORD-5700.pdf?BtThxW=gAjJMV#page=243)

### Item 4.4 continuation. Radial shaft lip seals

Generate the SKF HMS5 single-lip and HMSA10 auxiliary-lip profiles for 521 basic-execution catalogue sizes, of which 117 are marked ISO/DIN. The commands select RG nitrile or V fluoro rubber metadata. IFC readback passed for both designs at all 521 sizes and six additional compound selections. Keep one 40 × 62 × 8 mm HMSA10 RG draft. The three closed solids represent the elastomer, insert and spring. The main lip meets the nominal shaft in the model, with selected clearance at the non-contact auxiliary lip. The section, garter spring envelope and smooth casing are schematic within the published mounting dimensions. [ISO 6194-1:2007](https://www.iso.org/standard/34678.html), [SKF profile and materials](https://cdn.skfmediahub.skf.com/api/public/09433a92e9164581/pdf_preview_medium/09433a92e9164581_pdf_preview_medium.pdf#page=106), [SKF size tables](https://cdn.skfmediahub.skf.com/api/public/09433a92e9164581/pdf_preview_medium/09433a92e9164581_pdf_preview_medium.pdf#page=108)

### Item 4.4 continuation. B-series transmission roller chains

Generate straight SKF B-series roller chain segments across 46 simplex, duplex and triplex designations. Select the pitch count and whether the initial complete link is inner or outer. The output contains separate plates, pins, bushes and rollers. IFC readback passed for both start forms at each designation and additional short and extended segments, totalling 98 checks. Keep one 08B-1 three-pitch draft with 12.70 mm pitch, Ø8.51 mm rollers and 7.75 mm inner clear width. The dataset uses the exact 9.525 mm and 15.875 mm pitches for 06B and 10B. CAD selects contours, bushing sections and clearances within the catalogue envelope. [ISO 606:2015](https://www.iso.org/standard/61232.html), [SKF B-series chain drawing and table](https://cdn.skfmediahub.skf.com/api/public/095119402ce10246/pdf_preview_medium/095119402ce10246_pdf_preview_medium.pdf#page=77), [SKF exact pitch reference](https://www.skf.com/au/industries/agriculture/agri-sprocket-unit)

### Item 4.4 continuation. ISO 606 B-series Type A sprockets

Generate 9–150 teeth for the 46 B-series chain designations, with a blank bore or a nominal through bore and an optional tip diameter within the formula limits. Use the minimum roller seating gap, nominal asymmetric tooth-width tolerance midpoint, tooth-side relief and duplex or triplex spacing from ISO 606. The Sculta IFC exporter reads a sampled closed mesh from its scoped temporary script directory. IFC readback passed 55 cases, including all 46 chain designations at 19 teeth, tip diameter limits, blank bores and the 150-tooth 72B-3 endpoint. Keep one 08B-1 19-tooth draft with a Ø20 mm bore. [ISO 606:2015](https://www.iso.org/standard/61232.html), [BIS equivalent formula tables](https://www.services.bis.gov.in/tmp/PGD30923185_04042024_2.pdf#page=26), [Wippermann tooth-side relief drawing](https://wippermann.s3.amazonaws.com/dokumente/en/product-catalogs/main-catalogue-wippermann-cat-2015-en.pdf#page=94)

### Item 4.4 continuation. Classical and narrow V-belt pulleys

Use ISO 4183:1995 Figure 1 and Tables 2–6 for 259 preferred profile and datum diameter combinations across Y, Z, A, B, C, D, E, SPZ, SPA, SPB and SPC. Select one to 64 grooves, a plain through bore or blank, and a symmetric face margin at or above the tabulated minimum. The generator uses the diameter-dependent nominal flank angle and minimum radial groove depths. Sculta IFC readback passed all 259 profile and diameter combinations plus 14 bore, face margin and groove count cases. Keep one SPA three-groove draft at Ø125 mm datum diameter with a Ø24 mm bore. This recipe implements the 1995 edition. The dimensional tables of the 2026 replacement are pending review. [ISO 4183:1995](https://www.iso.org/standard/25817.html), [Figure 1 and dimensional tables](https://cdn.standards.iteh.ai/samples/25817/ae47c2ed867549cbadc47a63b459cf35/ISO-4183-1995.pdf#page=4), [ISO 4183:2026](https://www.iso.org/standard/88705.html)

### Item 4.4 continuation. Industrial V-ribbed pulleys

Use ISO 9982:2021 Figures 1 and 2 and Tables 2 and 3 for PH, PJ, PK, PL and PM profiles. Select the effective diameter, up to 32 grooves, the finished through bore or blank, and the face margin. Compute the 40° flanks from the nominal diameter over the checking balls and use tangent circular crest transitions and groove roots. Sculta IFC readback passed 23 cases including all profile minimum diameters and two 32-groove cases. Readback recovered the checking-ball diameter over the measured flanks. Keep one P6PK80 draft with a Ø20 mm bore. The generator represents a solid body with a plain bore. [ISO 9982:2021](https://www.iso.org/standard/82249.html), [Figures and groove table](https://cdn.standards.iteh.ai/samples/82249/c7d14d23476b448d857a13666c81eef4/ISO-9982-2021.pdf#page=9), [Minimum effective diameters](https://cdn.standards.iteh.ai/samples/82249/a7ef32cec9af4d4d92bc9e3e6a173963/ISO-9982-2021.pdf#page=11)

### Item 4.4 continuation. Industrial V-ribbed belts

Use ISO 9982:2021 Figure 4 and Tables 8–10 for PH, PJ, PK, PL and PM rib profiles and covered effective lengths. Generate 1–32 ribs with nominal width, reference height and selected tangent rib radii. Use a circular free loop or an equal-pulley layout with straight spans and two semicircular wraps derived from the requested effective length. The circular shape and 0.04 mm radial seating clearance are CAD selections. Sculta IFC readback passed 54 cases spanning five profiles, length tolerance transitions and both layouts, including the 17,000 mm and 32-rib endpoints. The 6PK800 draft uses Ø80 mm equal pulleys at 274.336 mm centres. Readback of the belt and independently generated PK pulley section measured radial clearance from 0.040 to 0.232 mm. [ISO 9982:2021](https://www.iso.org/standard/82249.html), [Belt rib profile](https://www.normsplash.com/FreeDownload/114785584/ISO-9982-2021-en.pdf#page=14), [Belt dimensions](https://www.normsplash.com/FreeDownload/114785584/ISO-9982-2021-en.pdf#page=15), [Length tolerances](https://www.normsplash.com/FreeDownload/114785584/ISO-9982-2021-en.pdf#page=17)

### Item 4.4. Steel bearing ball

Generated one nominal Ø6.350 mm [ISO 3290-1:2014](https://www.iso.org/standard/60132.html) representative. IFC readback verified a centered closed mesh, 6.350 mm bounds in all three axes and the nominal vertex radius. Ball gauge and precision grade are distinct source attributes. The representative carries the nominal size only.

### Item 4.4 continuation. Steel cylindrical roller

Generated one nominal Ø4 × 6 mm [ISO 12297-1:2021](https://www.iso.org/standard/76434.html) representative. IFC readback checked the closed mesh and both 0.30 mm circular corner profiles, selected within the dimension limits. The rolling surface is a nominal cylinder.

### Item 4.4 continuation. Rounded-end needle roller

Generated one nominal Ø3 × 13.8 mm [ISO 3096:2018](https://www.iso.org/standard/67519.html) representative from its preferred length series. IFC readback checked closure, nominal diameter and length, and the two selected hemispherical end envelopes.

### Item 4.4 continuation. Individual tapered roller

Generated a manufacturer-series tapered roller envelope using QIBR's 10.017 × 17.52 mm, 4° reference. The included angle interpretation is an inference from the listed mass. A simple frustum gives about 9.56 g versus the listed 9.46 g. Readback checked a 17.52 mm length, Ø10.017 mm and Ø8.793 mm end diameters, the resulting 4° included angle and closure. Exact end and rolling-surface profiles require a dimensioned manufacturer drawing.

### Item 4.4 continuation. Bearing mounting envelopes

Generated six SKF representatives. Dimensions in millimetres are bore × outside diameter × overall width. IFC readback verified both end faces, the three dimensions and closed annular geometry for every draft. The models encode the mounting envelope. Bearing rings, rolling elements and cages require separate source geometry.

| Bearing type | Designation | Dimensions | Dimension plan |
|---|---|---|---|
| Deep groove | 6204 | 20 × 47 × 14 | [ISO 15:2017](https://www.iso.org/standard/69977.html) |
| Angular contact | 7205 BEP | 25 × 52 × 15 | ISO 15:2017 |
| Thrust | 51104 | 20 × 35 × 10 | [ISO 104:2015](https://www.iso.org/standard/62974.html) |
| Cylindrical roller | NU 206 ECP | 30 × 62 × 16 | ISO 15:2017 |
| Needle roller | NA 4904 | 20 × 37 × 17 | [ISO 1206:2023](https://www.iso.org/standard/85375.html) |
| Tapered roller | 30205 J2/Q | 25 × 52 × 16.25 | [ISO 355:2019](https://www.iso.org/standard/73836.html) |

### Item 4.4 continuation. Plain and flanged wrapped bushes

Generated SKF PCM 202315 E and PCMF 202315 E representatives for the cylindrical and flanged forms covered by [ISO 3547-1:2018](https://www.iso.org/standard/70443.html). IFC readback verified closed annular meshes, Ø20 mm bore, Ø23 mm sleeve diameter and 15 mm overall width, plus the flanged form's Ø30 × 1.5 mm flange. The installed envelopes use square edges and a closed joint. [SKF plain bush drawing](https://www.tme.com/Document/5fbfcb303b5d1a3d74064097d2203a10/212.pdf), [SKF flanged bush drawing](https://www.tme.com/Document/d36fc3eafc7c6510a33ea2d15a916fc6/224.pdf)

### Item 4.4 continuation. Crowned yoke track roller

Generated one INA LR203NPPU representative. IFC readback verified the Ø17 mm bore, Ø47 mm maximum outside diameter, 12 mm width, R500 mm axial crown and closed annular topology. The model represents the mounting and running surfaces as one envelope. [Schaeffler track roller drawing and dimension table](https://www.schaeffler.com/remotemedien/media/_shared_media/08_media_library/01_publications/schaeffler_2/catalogue_1/downloads_6/prg_us_us.pdf#page=84)

### Item 4.4 continuation. Closed linear ball bush

Generated one THK LM20UU mounting envelope. IFC readback verified its Ø20 mm shaft opening, Ø32 mm outside diameter, 42 mm overall width and both Ø30.5 × 1.6 mm retaining grooves across a 30.5 mm outside span. The generator uses the THK LM series drawing and treats [ISO 10285:2007](https://www.iso.org/standard/32465.html) as the reference for boundary dimensions and tolerances. [THK catalogue, Model LM](https://tech.thk.com/en/products/pdf/en_a04_042.pdf)

### Item 4.4 continuation. Top-mounted guide rail

Generated one 180 mm HGR15R representative and used a separate 132 mm minimum-length output for verification. Both closed IFC meshes retained their 15 × 15 mm section, three Ø4.5 mm clearance holes, Ø7.5 mm counterbores 5.3 mm deep and 60 mm pitch. The symmetric end margins changed from 30 to 6 mm. Each allowed cut length uses the largest symmetric hole count that fits the documented margins. The rectangular rail envelope preserves the mounting dimensions. Raceways need a detailed section drawing. [HIWIN assembly instructions, §12.4.1](https://www.hiwin.pl/medias/sys_master/hiwinDocumentMedia/h9e/h99/14745346342942/HIWIN%20ASSEMBLY%20INSTRUCTIONS%20LINEAR%20GUIDEWAY/HIWIN-ASSEMBLY-INSTRUCTIONS-LINEAR-GUIDEWAY.PDF?attachment=true#page=90)

### Item 4.4 continuation. Flanged linear guide block

Generated one HGW15CC envelope aligned with the HGR15R rail mounting plane. IFC readback verified a closed mesh with a 61.4 × 47 mm footprint, 24 mm installed height, 4.3 mm underside height, matching 15 mm rail channel and four holes on a 30 × 38 mm pattern. The M5 mounting interfaces use selected Ø4.2 mm smooth cores. The CAD is an installation envelope with a simplified exterior. [HIWIN HGW/QHW guide block dimensions](https://www.hiwin.pl/medias/sys_master/hiwinDocumentMedia/h9e/h99/14745346342942/HIWIN%20ASSEMBLY%20INSTRUCTIONS%20LINEAR%20GUIDEWAY/HIWIN-ASSEMBLY-INSTRUCTIONS-LINEAR-GUIDEWAY.PDF?attachment=true#page=76)

### Item 4.5. Hot-rolled solid steel bars

Generated one 160 mm representative for each of the circular, square, hexagonal and flat forms. IFC readback verified closed solid meshes, nominal sections, cap areas and cut length. A separate 275 mm check preserved the flat bar's 40 × 8 mm section. The 96-sided round mesh approximates the circular area, and the polygonal sections use nominal sharp corners.

| Form | Nominal section | Source |
|---|---|---|
| Round | Ø20 mm | [EN 10060:2003](https://www.dinmedia.de/en/standard/din-en-10060/63765830), Table 1 |
| Square | 20 × 20 mm | EN 10059:2003, Table 1, [nominal square section range](https://ws-stahl.eu/products/rolled-and-forged-bar-steel/) |
| Hexagonal | 19 mm across flats | [EN 10061:2003 nominal sections](https://uyarcelik.com/en/our-products/hot-rolled-steels/hot-rolled-hexagonal-steel/) |
| Flat | 40 × 8 mm | [EN 10058:2018](https://www.dinmedia.de/de/norm/din-en-10058/293454414), [40 × 8 mm section entry](https://terboinox.com/en/product/stainless-steel/bars/flat-bars) |

### Item 4.5 continuation. Hot-finished structural hollow sections

Generated one 240 mm representative for each of CHS 48.3 × 3.2, SHS 50 × 50 × 4 and RHS 90 × 50 × 4. IFC readback verified closed wall meshes, open bores, outside dimensions, cut length and end annulus areas. Square and rectangular sections use the calculation radii of 1.5 times the wall outside and one wall thickness inside. These radii define the nominal calculation sections. [EN 10210-2:2019](https://www.dinmedia.de/en/standard/din-en-10210-2/306846700), [Celsius section tables](https://www.tatasteel.com/media/14622/celsius-overview-brochure-all.pdf)

### Item 4.5 continuation. Open structural steel sections

Generated one 300 mm representative each for an equal angle, tee, parallel channel, narrow-flange I-section and wide-flange H-section. IFC readback verified closed meshes, nominal bounds and cut length. CAD cap areas differ from the rounded published values by at most 0.26%. The tee includes the documented 2% flange and stem slopes.

| Designation | Key section dimensions | Drawing and dimensions |
|---|---|---|
| L 50 × 50 × 5 | 7 mm root and 3.5 mm toe radii | [EN 10056-1:2017 angle table](https://sections.arcelormittal.com/repository2/Sections/Sections_MB_ArcelorMittal_FR_EN_DE.pdf#page=108) |
| T 50 | 50 × 50 mm, 6 mm nominal flange and stem, 6 mm root | [EN 10055:1995 tee drawing](https://www.eurometals-steel.de/images/em_pdfs/T-Bars.pdf) |
| UPE 100 | 100 × 55 mm, 4.5 mm web, 7.5 mm flange, 10 mm root | [EN 10365:2017 UPE section table](https://orangebook.arcelormittal.com/node/253) |
| IPE 100 | 100 × 55 mm, 4.1 mm web, 5.7 mm flange, 7 mm root | [EN 10365:2017 IPE section table](https://orangebook.arcelormittal.com/index.php/node/232) |
| HE 100 A | 96 × 100 mm, 5 mm web, 8 mm flange, 12 mm root | [EN 10365:2017 HE section table](https://orangebook.arcelormittal.com/node/16) |

### Item 4.5 continuation. Standard aluminium angles, channels, tees and tubes

Generated six 160 mm Aliplast die-section representatives from its 2021 catalogue. IFC readback verified closed meshes, nominal dimensions, tube openings and cap areas. The calculated masses per metre at 2,700 kg/m³ agreed with the catalogue values within 0.5%. The profile geometry comes from the die drawings. [Aliplast standard profile catalogue, §1.1 and §1.3–1.7](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf), [EN 755-9:2016 extruded profile tolerances](https://www.dinmedia.de/en/standard/din-en-755-9/254894632)

| Form | Die | Nominal section, mm |
|---|---|---|
| Angle | M1.90019 | 30 × 30 × 3 |
| Channel | M1.90367 | 20 × 20 × 1.5 |
| Tee | M1.90126 | 60 × 50 × 2.5 |
| Round tube | M1.90242 | Ø60 × 2 |
| Square tube | M1.90024 | 30 × 30 × 3 |
| Rectangular tube | M1.90006 | 40 × 20 × 2 |

### Item 4.5 continuation. Four-sided aluminium T-slot section

Generated one 160 mm TS20-20M fit envelope. IFC readback verified a closed mesh with a through core bore, 20 × 20 mm external dimensions, four 5 mm openings, 11.5 mm pocket widths and a Ø4.3 mm core bore. The generator records the selected lip, shoulder and floor dimensions as inputs. Use the actual die cross-section for details of the web and fillets. [Alufab engineering catalogue, TS20-20M drawing](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=2)

### Item 4.5 continuation. Sawn and planed timber and rectangular glulam

Generated separate sawn 50 × 150 mm, planed 45 × 145 mm and GL24h 120 × 240 mm glulam profiles at 2,400 mm cut length. IFC readback verified nominal sections, length and closed meshes. The glulam model has four 4 mm diagonal chamfer faces and records its six 40 mm nominal laminations in metadata. [Swedish Wood nominal sections](https://www.swedishwood.com/wood-facts/choosing-wood/wood-grades/), [EN 336:2013](https://www.dinmedia.de/en/standard/din-en-336/186058741), [Schneider EN 14080 glulam dimensions and edge profile](https://www.schneider-holz.com/en/products/timber/glulam-glued-wood/glulam/)

### Item 4.6. Smooth and ring-shank nails

Generated a Ø3.4 × 70 mm plain wire nail with a Ø7.7 mm round flat head and selected 0.9 mm head thickness. Also generated a CNA4.0 × 40 type 1 ring-shank nail with a 38.5 mm under-head length, Ø7 mm head, tapered neck and 25 mm ringed region. IFC readback verified the lengths, head and shank dimensions, ring crests and mesh closure. The CNA uses a selected 1.25 mm ring pitch and a conical approximation of the documented pyramid point. [EN 10230-1:1999](https://www.dinmedia.de/en/standard/din-en-10230-1/26047032), [ETA-04/0013, Annex A](https://www.strongtie.dk/sites/default/files/field_media_file_2/2023/09/29/193354/eta-04-0013-2019-12-11-cor1.pdf#page=10)

The CNA generator covers all 16 type, diameter and length combinations in Annex A. The 4.0 mm shank accepts either the 7 mm or 8 mm head through `--head-diameter-mm`, for 26 valid combinations in total. IFC readback checked all combinations against the source, including the distinction between the nominal designation and the actual under-head length, the neck, and the ring extent. The generator fits equal CAD ring intervals to the documented profile length using a target pitch of 1.25 mm. The existing 40 mm draft remains the representative. [ETA-04/0013, Annex A](https://www.strongtie.dk/sites/default/files/field_media_file_2/2023/09/29/193354/eta-04-0013-2019-12-11-cor1.pdf#page=10)

The round flat-head wire nail recipe implements 19 shank and head diameter pairs from the authorized DIN EN 10230-1 Table 1 reproduction. Figure 1 measures length from the top of the head to the point. The revised Ø3.4 × 70 mm draft has a 70 mm overall length and a 69.1 mm under-head length. Set `--length-mm` to the required overall length. The 40° conical point and head thickness proportional to shank diameter are CAD selections. [EN 10230-1:1999](https://www.dinmedia.de/en/standard/din-en-10230-1/26047032), [Figure 1](https://cdn.standards.iteh.ai/samples/20193/96884efd624148e38f212bc0fc8e65ee/SIST-EN-10230-1-2000.pdf#page=7), [Table 1 reproduction](https://fasten.it/en/norms/norm/din_en_10230_1)

### Item 4.6 continuation. Wide-crown construction staple

Generated a BeA 246 VZHZ staple at nominal 75 mm length with a 74.5 mm basic length, 27.3 mm crown and 1.84 × 2.12 mm wire section. The shared recipe covers 20 geometry combinations across galvanized VZHZ and stainless NRHZ. IFC readback verified both 80° chisel points, the basic length, wire and crown dimensions, and closed topology for each combination. The crown bend radius of 2.8 mm is a CAD selection. The length choices follow the ETA tables within the reviewed Type 246 ranges and are subject to commercial availability. [ETA-15/0860, Annex 1.5](https://www.dibt.de/pdf_storage/2021/ETA-15%210860%288.06.03-151%2121%29e.pdf#page=9), [Annex 1.6](https://www.dibt.de/pdf_storage/2021/ETA-15%210860%288.06.03-151%2121%29e.pdf#page=10), [Table A.3.6](https://www.dibt.de/pdf_storage/2021/ETA-15%210860%288.06.03-151%2121%29e.pdf#page=15)

### Item 4.6 continuation. Countersunk wood screw and hex-head coach screw

Generated a 5 × 50 mm SPAX-S countersunk T25 wood screw with a 32 mm nominal threaded portion and an 8 × 50 mm hex-head coach screw with a 30 mm nominal threaded portion. IFC readback verified closed meshes, head dimensions, root and crest diameters and pitches of 2.5 and 3.6 mm. Point length matched the nominal models within 0.002 mm. The models use Sculta's trapezoidal helical flanks, runouts, conical CAD points and a selected T25 recess depth. [SPAX geometry, ETA-12/0114 (2024), Annex A1](https://media.cdn.bauhaus/8dc8/m/4593692/1/QNG-ready_Nachweisdokument.pdf#page=27), [DIN 571:2016-12](https://www.dinmedia.de/en/standard/din-571/264089011)

The DIN 571 coach-screw recipe covers nine nominal diameters from 4 to 20 mm and 106 diameter and length pairs. It uses DIN 7998 root diameters and pitches. The nominal partial thread defaults to 60% of the under-head length. Set `--thread-length-mm` to choose a longer partial thread. The generator uses a regular hex head, a conical CAD point and approximate thread flanks. IFC readback verified all default combinations and six longer-thread examples. The largest observed tip length deviation was 0.0025 mm. One 8 × 50 mm draft represents the family. [DIN 571:2016-12](https://www.dinmedia.de/en/standard/din-571/264089011), [DIN 7998:1975-02](https://www.dinmedia.de/de/norm/din-7998/547572), [DIN 571 minimum partial-thread length](https://www.birkhofer-shop.com/WebRoot/Sage/Shops/BirkhoferVerbindungselemente/MediaGallery/TechData/DIN_571.pdf), [Émile Maurin Ø7 mm engineering sheet](https://fixation.emile-maurin.fr/custom/docs/modele/10901_f2/vis-bois-tete-hexagonale-din-571-acier-zn-pdf-47-ko-10901-lmod1.pdf)

The SPAX-S flat countersunk recipe covers the 2024 Annex A1 hexalobular options for seven nominal diameters, with full- and partial-thread lengths and both drive sizes for Ø3.5 mm. The Ø3 mm designation uses the 3.1 mm thread crest specified by the annex. The nominal length includes the head. All 161 combinations passed IFC readback for closed geometry, head and socket dimensions, thread pitch and tip position. The draft represents a 5 × 50 mm partial-thread screw. ISO 10664 nominal diameters define the simplified socket. Socket depths, thread flanks and point profiles are CAD selections. EOTA lists a later 2025 assessment. [SPAX ETA-12/0114 (2024), Annex A1](https://mcprod.spax.com/media/documents/e/u/EUROPEAN_TECHNICAL_ASSESSMENT_ETA-12-0114.PDF#page=14), [ISO 10664:2014](https://www.iso.org/standard/63207.html), [EOTA issue register](https://www.eota.eu/etassessments/21947)

The same SPAX-S recipe now generates 145 Type Z selections from Annex A1 with Z1 at Ø2.5 and Ø3 mm, Z2 from Ø3.5 to Ø5 mm, and Z3 at Ø6 mm. Each full- and partial-thread selection passed IFC readback for the tapered cross, shallow diagonal reliefs, pitch and point. ISO 4757 supplies the selected arm width. Recess span, penetration depth and floor shape are CAD selections. The catalogue retains the single 5 × 50 mm T25 sample and its IFC mesh. [SPAX ETA-12/0114 (2024), Annex A1](https://mcprod.spax.com/media/documents/e/u/EUROPEAN_TECHNICAL_ASSESSMENT_ETA-12-0114.PDF#page=14), [ISO 4757:1983](https://www.iso.org/standard/10742.html)

### Item 4.6 continuation. Straight anchor rod

Generated a 3/4-10 UNC Grade 36 rod at a selected overall length of 18 in, with 4 in of projecting-end thread and 2 in of embedded-end thread. The generator accepts each threaded length separately. IFC readback verified the nominal body diameter, overall length, smooth pitch-diameter regions and closed topology for both one- and two-ended variants. An overlapping thread request failed validation before modeling. [ASTM F1554-20](https://store.astm.org/f1554-20.html), [ASME B1.1-2024](https://www.asme.org/wwwasmeorg/media/codes-standards/find-codes/c-t_b1_1_2024.pdf)

The shared uncoated anchor-rod recipe covers 18 UNC and 13 optional 8 UN designations from 1/2 through 4 in. The grade and thread class are selectable within the supported ranges. The generator takes user-supplied lengths for the body, thread and optional 90° hook. For a fully threaded straight rod, set the projecting thread equal to the full length. The models use smooth basic pitch-diameter thread geometry. IFC readback verified 152 exports across all designations, including one-end, two-end, fully threaded and 90° hook geometry. [ASTM F1554-20, Tables 2 and 4 and Section 11.1](https://store.astm.org/f1554-20.html), [ASME B1.1-2024](https://www.asme.org/wwwasmeorg/media/codes-standards/find-codes/c-t_b1_1_2024.pdf)

### Item 4.6 continuation. HV structural bolting assembly

Generated an M16 × 60 bolt, 27 mm AF × 13 mm nut and two Ø17 × Ø30 × 4 mm chamfered washers as separate IFC parts. Readback verified closed part meshes, 32 mm grip between washers, 40 mm clamp between head and nut, the 28 mm bolt thread region and washer chamfers. The grip argument locates the nut and washer within the selected dimensional table. The bolt uses a smooth pitch-diameter envelope and the nut uses a clearance bore. [EN 14399-4:2015](https://www.dinmedia.de/en/standard/din-en-14399-4/207944502), [EN 14399-6:2015](https://www.dinmedia.de/en/standard/din-en-14399-6/207944614), [PGB dimension tables](https://pgbeuecommerce.blob.core.windows.net/cmsfiles/downloads/brochures/hv_manual_en.pdf)

The HV recipe covers the 184 bolt designation and length pairs in EN 14399-4 Annex A. IFC readback verified separate closed bolt, nut and washer meshes at both clamp limits for every pair, for 368 exports. Use `--grip-mm` for the clamped material thickness between the two washers. The calculator adds their thicknesses before checking the specified clamp range. The washer recipe uses the nominal thickness and selected diameter and chamfer limits from EN 14399-6 Table 2. [EN 14399-4 Annex A](https://sahandpoulad.com/wp-content/uploads/2024/05/14399-4.pdf#page=22), [EN 14399-6 Table 2](https://cdn.standards.iteh.ai/samples/36674/f96e3f82c4174e3383b501fa660bb5fd/SIST-EN-14399-6-2015.pdf#page=9)

### Item 4.6 continuation. Straight reinforcement bar

Generated one nominal Ø12 mm B500B representative at 160 mm cut length with selected Ø11.6 mm core, 0.65 mm rib height and 8 mm axial rib pitch. IFC readback verified closed topology, cut planes, core and the skewed rib period. A separate 6,000 mm export verified the nominal circular mode. The continuous slanted CAD ribs approximate the visible surface. Stock rib rows, markings and relative rib area require a measured or detailed supplier section. [BS 4449:2005+A3:2016](https://www.normsplash.com/Samples/BSI/114736252/BS-4449-2005-A3-2016-en.pdf), [Çebitaş rib limits](https://www.cebitas.com.tr/downloads/BS-4449-B500B-2.pdf)

The straight-bar recipe covers ten diameters from 6 to 50 mm and records the tabulated nominal section and mass per metre. The caller supplies the cut length and can select B500A, B500B or B500C in the receipt. Nominal circular geometry passed readback at 160, 6,000 and 12,000 mm for each diameter and grade. The selected rib approximation remains available for B500B Ø12 mm and passed checks at 80, 160 and 320 mm. [BSI BS 4449:2005+A3:2016](https://knowledge.bsigroup.com/products/steel-for-the-reinforcement-of-concrete-weldable-reinforcing-steel-bar-coil-and-decoiled-product-specification), [Table 7 dimensional reference](https://regbar.com/wp-content/uploads/2019/09/BS-4449-2005A2-2009.pdf#page=14), [2016 dimensional cross-check](https://magit.blob.core.windows.net/assets/UploadFiles/e719cf77-1b15-4472-9467-b4630549b3a9.pdf#page=5)

### Item 4.7. Universal and flush solid rivets

Generated MS20470AD4-6 and MS20426AD4-6 from the last public MS drawings. IFC readback verified closed meshes, Ø0.125 in shanks, the 0.375 in length at the respective head datums, Ø0.250 in universal and Ø0.225 in flush head diameters, and the 100° flush cone. The universal head uses a rounded envelope at a selected 0.059 in height, and the models record the AD alloy code without head markings. The current NASM documents are listed in ASSIST. [MS20470H drawing](https://www.aaestore.com.au/media/specs/MS20470.pdf), [MS20426L drawing](https://www.ibiblio.org/apollo/Documents/assist.dla.mil/MS20426L.pdf), [NASM20470](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=203891), [NASM20426](https://quicksearch.dla.mil/qaDocDetails.aspx?ident_number=203883)

### Item 4.7 continuation. Universal and flush blind rivets

The ISO 15977:2002 open-end blind rivet recipe covers 56 nominal diameter and sleeve-length combinations with published grip ranges. The unset assembly has an aluminium alloy sleeve and a separate steel break-pull mandrel. The sleeve uses the tabulated maximum head diameter and height. The mandrel's minimum projection is the default, with a user-selectable greater projection. Crown, tip and bulb contours follow the Figure 1 envelope with simplified radii. One 4 × 12 mm representative covers this industrial rivet family. [ISO 15977:2002](https://www.iso.org/standard/29619.html) · [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/29619/49f14fd35d504f5eb7f34d3fa5cff250/ISO-15977-2002.pdf#page=6)

The ISO 15978:2002 recipe adds 39 countersunk variants to the same generator. The nominal 120° cone uses the maximum head diameter and derives a head height within the table limit. Length, blind length and mandrel projection use the top face of the countersunk head. The recipe uses ISO 15978's own grip schedule. [ISO 15978:2002](https://www.iso.org/standard/29620.html) · [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/29620/c637b1b8b7ad47fa8231131abc5447b7/ISO-15978-2002.pdf#page=6)

The ISO 15979:2002 steel-on-steel rounded-head recipe adds 48 combinations. It uses its own mandrel diameters and grip limits, including the 4 mm schedule that skips 25 mm and lists 30 mm. The shared assembly geometry remains an unset sleeve and mandrel. [ISO 15979:2002](https://www.iso.org/standard/29621.html) · [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/29621/3a2399937a72462cb7a264c91e11ec6b/ISO-15979-2002.pdf#page=6)

The ISO 15980:2002 steel-on-steel countersunk recipe adds 43 combinations with the 120° head and the top-face length datum. Its grip table ends at the 25 mm listed length and gives separate limits for several short and mid-length sizes. [ISO 15980:2002](https://www.iso.org/standard/29622.html) · [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/29622/17c7595d4a42412a8b3a833b6a5a0c8d/ISO-15980-2002.pdf#page=6)

The ISO 15973:2000 closed-end recipe covers 20 reported size and length pairs. The sleeve has an integral blind cap and encloses the mandrel bulb. The head and sleeve envelope and mandrel shank use tabulated values. Cap wall, mandrel pocket and bulb profile are CAD assumptions because Figure 1 gives the external envelope. The 4 × 12.5 mm representative shows this closed construction. [ISO 15973:2000](https://www.iso.org/standard/29615.html) · [Table 1](https://cdn.standards.iteh.ai/samples/29615/71c88084a02f403aaad5c3fbc79fb246/ISO-15973-2000.pdf#page=6)

The ISO 15974:2000 countersunk closed-end recipe covers 17 combinations. Figure 1 locates the 120° cone and sleeve length at the top face. The size-specific grip intervals follow Table 1, including the minimum grip changes for 4 × 8 mm and 4.8 × 8.5 mm. This head option uses the closed-end family's existing catalogue representative. [ISO 15974:2000](https://www.iso.org/standard/29616.html) · [Figure 1](https://cdn.standards.iteh.ai/samples/29616/9bdc4d0dc8324b5c9a3f01a41854dfde/ISO-15974-2000.pdf#page=5)

The ISO 15975:2002 recipe adds 10 closed-end combinations with commercially pure aluminium sleeves and aluminium alloy mandrels. The grip schedule includes the 4 × 11.5 mm size and 4.8 × 18 mm with a 9.5–13.5 mm grip. [ISO 15975:2002](https://www.iso.org/standard/29617.html) · [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/29617/486136d308574a63b980132270aed8ee/ISO-15975-2002.pdf#page=6)

Generated CR3213-4-02 and CR3212-4-02 unset sleeve envelopes. Both independent IFC readbacks verified closed annular meshes, the 0.224 in sleeve dimension, Ø0.126 in shank and the Ø0.250 in universal or Ø0.225 in flush head. The receipt records the grip band and mounting hole range. Sleeve opening is selected CAD geometry. Stem, lock collar and set geometry require their own source drawings. [Cherry Aerospace CA-1011, pages 9 and 10](https://www.cherryaerospace.com/docs/catalogs/CA-1011.pdf#page=9)

### Item 4.7 continuation. Airframe and close-tolerance hex bolts

Generated undrilled AN3-10A and NAS6204-10 representatives. IFC readback verified closed meshes, both 0.625 in grips, 1.031 and 0.995 in under-head lengths, 0.1875 and 0.2490 in body diameters, and hex dimensions. The thread geometry uses smooth pitch-diameter envelopes. The receipts distinguish UNF-3A and UNJF-3A and carry the selected material and finish descriptions. [NASM3THRU20](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=207526), [AN3-10A drawing](https://www.airfasco.com/drawings/AN/AN3-AN20/AN3/pdf/A/AN3-10A.pdf), [NAS6203 through NAS6220 Rev 10](https://www.aaestore.com.au/media/specs/NAS6203_THRU_NAS6220.pdf)

### Item 4.7 continuation. Structural cross-recess pan screw

Generate all 307 Table III dash numbers across the seven MS27039F thread designations, including the short-screw groups with a selected 0.032 in runout and no tabulated grip. Use the tabulated under-head lengths and grips, select Table I midpoints for the shank, head and fillet, and model the Figure 1 tip chamfer at 45°. Material and finish codes are available for anodized aluminium, cadmium-plated or uncoated manganese bronze, cadmium-plated alloy steel and passivated A286. The geometry uses a selected crown, simplified cross recess and smooth pitch-diameter thread envelope. [MS27039F drawing](https://www.aaestore.com.au/media/specs/MS27039.pdf), [DLA drawing history](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=41014), [NASM27039 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=207474)

Sculta IFC readback verified all 307 geometry variants. The five material and finish examples also passed part-number checks. The single MS27039-1-13 catalogue draft uses the revised fillet and tip and retains its 0.844 in under-head length, 0.375 in grip and Ø0.365 in head.

### Item 4.7 continuation. Straight precision dowel

Generated MS16555-29 at the 0.750 in length and selected Ø0.1252 in body diameter. IFC readback verified closed topology, Ø0.113 in lead-in face and the rounded end using a selected 0.025 in radius. The representative uses the carbon or alloy steel plain designation in Table II. [MS16555C, Tables I and II](https://www.ibiblio.org/apollo/Documents/assist.dla.mil/MS16555C.pdf), [NASM16555 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=208261)

### Item 4.7 continuation. Aircraft flat washer

Generated NAS1149F0332P. IFC readback verified a closed annulus with 0.203 in bore, 0.438 in outside diameter and 0.032 in thickness. The thicker NAS1149F0363P is a separate size row of the same generator and needs no additional representative. [NAS1149 dimensional cross-reference](https://spenceraircraft.net/downloads/spencer_aircraft_reference_guide.pdf#page=34)

### Item 4.7 continuation. Reduced-height ring-base locknut

Generated MS21042-3 with a selected Ø0.310 in base, 0.2475 in hex flats, 0.172 in overall height and Ø0.205 in entrance relief. IFC readback verified those dimensions, a Ø0.174 in smooth bore and a closed mesh. The locknut shoulder and bore are fit geometry. The receipt carries the 10-32 UNJF-3B designation. [MS21042M drawing](https://www.abbottaerospace.com/downloads/ms21042m-nut-self-locking-450f-reduced-hexagon-reduced-height-ring-base-non-corrosion-resistant-steel/), [NASM21042 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206413)

### Item 4.7 continuation. Fixed two-lug nutplate

Generated MS21047L3 with a 0.688 in rivet pattern, two Ø0.1005 in rivet holes, a selected Ø0.174 in smooth bore and a 0.250 in overall height. IFC readback verified a single closed part with all three holes, the boss diameter and external bounds. The lug contour and thickness are selected CAD geometry. The receipt records the steel, cadmium finish and dry-film lubricant designation. [MS21047F drawing](https://www.abbottaerospace.com/downloads/ms21047-nut-self-locking-plate-two-lug-low-height-steel-125-ksi-ftu-450f/), [BILD engineering dimensions](https://bildindustries.com/wp-content/uploads/2024/07/MS21047.pdf), [NASM21047 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206798)

### Item 5. Range verification

The 80 mm SPAX-S range endpoint produced a 9.8 MB IFC and exceeded the initial 8 MiB per-file export limit. The limit is now 32 MiB, with 64 MiB reserved above the 20 GB floor before writing. The retried export reopened as a closed mesh at 80 mm and retained the nominal head diameter.

Added four [checked recipes from publicly released drawings](data/component-recipes/README.md) to the repository so a fresh checkout can generate the two solid rivet types, the straight precision dowel and the structural pan screw. Each was exercised through the documented CLI with the Sculta IFC add-on and independently reopened. The broader local review set includes its dimension inputs for reproduction. Review of redistribution terms for that set remains with catalogue intake.

### Item 5. Catalogue intake and build verification

The local review index is `_local/standard-components/REVIEW.md`. It links 86 new proposals and four existing-entry improvements to their IFC, isometric preview, companion and checked intake form. All 90 representative packages have closed IFC meshes. Independent readback also passed for 110 generated parameter variations. The lowest free space recorded in the representative receipts was 25.52 GB after export.

The staged catalogue uses disposable IDs for the 86 new proposals and links the four improvements to their existing IDs. The build, sync and Jekyll checks passed in that isolated catalogue. SQLite and DuckDB returned identical results for all 90 proposals. The generated routes use the catalogue's raw asset URL convention and the site output contains zero CAD, image or database copies. Final catalogue IDs, approval of the remaining dimension inputs for redistribution and publication go through maintainer review.

### Item 4.7 continuation. Flush shear blind rivet

Generated one CR3214-4-03 unset sleeve at the 0.287 in drawing length from the theoretical head plane. The generator supports the reviewed grip dash numbers. Independent IFC readback verified that the representative and dash 04 both have closed annular meshes, a Ø0.126 in shank, a 100° cone extrapolating to Ø0.192 in, and a selected 0.004 in face setback within the drawing range. The local geometry uses a selected sleeve bore and a sharp cone-to-shank transition. The stem, collar, anvil and installed shape remain outside the sleeve model. [Cherry Aerospace CR3214 Rev AB, Tables I and III](https://www.cherryaerospace.com/docs/stdpg/cmax/CR3214.pdf)

### Item 4.7 continuation. 100° flat cross-recess machine screw

Generate all 231 length dash numbers across the 16 UNC-2A and UNF-2A thread designations in MS24693K Table II. The generator records the drawing's length tolerances and the ten material and finish codes, including the terminal B for black-oxide CRES. It uses a selected diameter within the Table I sharp rim limits, a 100° bearing cone, one pitch of runout through 2.000 in, and a 1.750 in thread envelope on longer sizes. The CAD geometry uses a sharp cone-to-shank transition, a simplified MS9006 cross recess and a smooth pitch-diameter thread envelope. Head marks and finishes are recorded by designation. [MS24693K Tables I and II and material codes](https://globalsupplyinc.com/wp-content/uploads/2020/05/MS24693K.pdf), [DLA drawing history](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=40616), [NASM24693 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=208611)

Sculta IFC readback verified all 231 geometries, including closure, head cone and recess, overall length, and the thread envelope. All ten drawing material examples also passed designation and length checks. The representative MS24693-C272 retains its IFC and preview bytes. The legacy `--size '10-32 CRES'` still regenerates the same geometry.

### Item 4.7 continuation. High-strength countersunk washer

Generated one MS20002C4 representative with a 45° chamfer for the bolt fillet. IFC readback verified a closed annulus, Ø0.531 in outside diameter, Ø0.256 in bore, Ø0.339 in chamfer mouth and 0.078 in thickness. The checked-in recipe covers 14 washer sizes with the drawing's nominal outside diameters and thicknesses and midpoints for the bore and chamfer diameters. [MS20002E sheet 1](https://globalsupplyinc.com/wp-content/uploads/2020/05/MS20002E.pdf), [NASM20002 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=208048)

### Item 4.2 continuation. Split helical spring washer

Generated one MS35338-44 representative and verified MS35338-46 through the same recipe. Sculta sweeps the section around the split helix with a twist correction to hold the section radial. IFC readback verified a single closed solid for each size, including both cut-end sections, the opening, the axial rise and the drawing's diameter limits. The free-state opening is selected at 6°, the end rise is 1.1 times the section thickness and the section is rectangular. Those CAD choices describe geometry for assembly views. [MS35338L, Table I](https://globalsupplyinc.com/wp-content/uploads/2020/07/MS35338L.pdf), [NASM35338 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=211830)

### Item 5 continuation. Verification after four new hardware types

The draft catalogue now contains 94 proposals, comprising 90 additions and four changes to existing records. All 94 representative packages and 127 generated parameter variants passed independent IFC readback. The build, sync and Jekyll site checks passed. SQLite and DuckDB returned identical results for the 94 drafts. All 94 routes, the exact raw CAD, companion and preview paths, and zero CAD, image or database copies in the site output were verified. Each new generator rejected an unsupported size or dash number without creating an IFC.

For the next locking washer form, MS35333K establishes the internal-tooth washer diameter and thickness limits and illustrates two acceptable forms. It refers to ASME B18.21.1 for the underlying requirements. Source a dimensioned tooth profile and forming geometry before claiming coverage beyond the mounting envelope. [MS35333K, Table I and drawing](https://globalsupplyinc.com/wp-content/uploads/2020/05/MS35333K.pdf), [NASM35333 adoption](https://quicksearch.dla.mil/qaDocDetails.aspx?ident_number=211831)

### Item 4.2 continuation. Internal-tooth lock washer

Generated one MS35333-39 representative and verified MS35333-40 using the same generator. MS35333K gives the bore, outside diameter and material thickness limits and illustrates two acceptable forms. ASME B18.21.1-2009 section 3.2 delegates tooth count, tooth length, rim width and free height to the manufacturer. The recipe selects those dimensions for a Type A assembly model with balanced tooth projection on both faces. IFC readback verified a single closed part, the bore and rim, and all 10 or 12 twisted tooth tips. [MS35333K drawing](https://globalsupplyinc.com/wp-content/uploads/2020/05/MS35333K.pdf), [ASME B18.21.1-2009 section 3.2](https://ssmalloys.com/wp-content/uploads/2024/10/ASME-B18.21.1.pdf), [NASM35333 adoption](https://quicksearch.dla.mil/qaDocDetails.aspx?ident_number=211831)

### Item 4.2 continuation. External-tooth lock washer

Generated one MS35335-33 representative from revision H and checked both ends of the carbon-steel size range. The 14-size recipe uses nominal midpoints of the bore, tooth outside diameter and thickness limits. The generator locates the outside diameter at the outermost corners of the twisted tips. IFC readback verified one closed solid per checked size, the round bore, rim thickness and all 12 tooth tips. The drawing leaves tooth count to the supplier. [MS35335H, Table I and Figure 1](https://quicksearch.dla.mil/WMX/Default.aspx?token=5774636), [DLA revision status](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=42152)

### Item 4.2 continuation. Internal and external tooth lock washer

Generated one MS45904-818 representative from the zinc-nickel series of MS45904C. The recipe covers all 25 current dash numbers listed in Table I. Sculta adds two staggered rows to a single rim. IFC readback at the representative and two size endpoints verified one closed solid, the rim thickness, the bore and outside diameter, and both rows of 12 twisted teeth. The tooth shape, twist and count are selected CAD geometry. [MS45904C, Table I and Figure 1](https://quicksearch.dla.mil/Transient/A7D455660BBA413B90662914EC3CB4D8.pdf)

### Item 4.2 continuation. Conical spring washer

Generated one DIN 6796 M10 free-state representative from the Böllhoff engineering sheet. The local recipe covers 12 nominal sizes. Sculta revolves the closed section with parallel conical faces. The generator calculates the slope from the selected free height and the thickness normal to the conical faces. IFC readback at M3, M10 and M24 verified a closed annulus, both diameters, the height relative to the outer bearing edge and the normal stock thickness. The CAD uses sharp section edges and the midpoint of the documented free-height range. [DIN 6796:2009-08](https://www.dinmedia.de/en/standard/din-6796/118048617), [Böllhoff engineering sheet](https://eshop.boellhoff.cz/out/media/pdf/DIN_6796_Stahl_Federstahl_mz___en.pdf)

### Item 4.6 continuation. Right-angle anchor rod

Generated one Grade 36, 3/4–10 UNC right-angle anchor rod at an inside shank length of 18 in, an inside hook length of 3 in, a 1.5 in inside bend radius and a 4 in projecting thread region. The caller supplies both hook dimensions. IFC readback at 18 in and 24 in verified a single closed part, the inside datum lengths, the hook end section, the bend radius and the smooth pitch-diameter projection. The model uses a circular bend section at the nominal shank diameter. [ASTM F1554-20](https://store.astm.org/standards/f1554), [ASTM F1554-17, Figure 1 length datums](https://www.boltnuts.net/wp-content/uploads/2021/04/ASTM-F1554-2017-Anchor-Bolt.pdf#page=5)

### Item 5 continuation. Washer and anchor rod catalogue verification

The staged catalogue contains 99 proposals, comprising 95 additions and four changes to existing records. Independent IFC readback passed for all representatives and 177 parameter variations. A separate check exported all 53 new washer size selections and measured their source-bound geometry. The build, sync and Jekyll site checks passed. SQLite and DuckDB returned identical results for the 99 proposals. All 99 routes and raw asset paths matched, and the site output contained zero CAD, image or database copies.

### Item 4.6 continuation. Heavy hex headed anchor rod

The shared ASTM F1554 rod generator accepts `--head-form hex` for 31 thread designations and `--head-form heavy-hex` for the 23 within the ASME heavy hex bolt table. IFC readback verified two under-head lengths for each of the 54 designation and head-form combinations, including the bearing plane and thread envelope. The existing Grade 36, 3/4–10 UNC heavy hex draft uses an 18 in under-head length, a 4 in projecting thread, a 1.231 in width across flats and a selected 0.469 in head height. The other heads use midpoints of the table limits. The CAD uses sharp head edges and smooth pitch-diameter threads. [ASTM F1554-20 Section 10.7](https://store.astm.org/f1554-20.html), [ASME B18.2.1-2012 Table 2](https://law.resource.org/pub/us/cfr/ibr/inc/asme/asme.b18.2.1-2012.pdf#page=18), [Table 3](https://law.resource.org/pub/us/cfr/ibr/inc/asme/asme.b18.2.1-2012.pdf#page=19)

### Item 4.6 continuation. Installed SD1 shear stud

The released Bolte SD1 recipe covers shank diameters 10, 13, 16, 19, 22 and 25 mm and accepts custom installed lengths within each ETA range. The 25 mm shank accepts 40 or 41 mm heads. IFC readback passed for 83 exports spanning 60 in-range stock examples, assessed endpoints, alternate heads and custom lengths. The single Ø22 × 125 mm draft retains its Ø35 × 10 mm head and Ø29 × 6 mm conical weld collar. Installed length runs from the plate contact plane to the head top. The model uses a simplified collar and the plate is a separate component. [ISO 13918:2017](https://www.iso.org/standard/67251.html), [Bolte SD1 technical dimensions](https://bolte.gmbh/download/Welding_studs_drawn_arc.pdf#page=9), [ETA-11/0120 Annex A2](https://www.bolte.gmbh/download/ETA-11-0120-en.pdf#page=6), [Annex A3](https://www.bolte.gmbh/download/ETA-11-0120-en.pdf#page=7)

### Item 4.6 continuation. HR structural bolting assembly

The System HR recipe implements all 168 size and length pairs with two washers in EN 14399-3 Annex A. It checks the grip against Table A.3 and the resulting clamp length against Table A.1. IFC readback verified four closed parts and the washer-faced HR nut at each grip boundary, for 336 exports. The shorter bolts that Table 2 specifies as fully threaded use a smooth pitch-diameter shaft from the bearing plane. The revised M16 × 80 draft uses a 48 mm grip and a 56 mm clamp within the two-washer limits, with a 38 mm bolt thread envelope. [EN 14399-3:2015](https://www.dinmedia.de/en/standard/din-en-14399-3/207944385), [Annex A](https://sepandpitch.com/wp-content/uploads/2023/12/BS-EN-14399-3-2015.pdf#page=22), [EN 14399-6 washer dimensions](https://cdn.standards.iteh.ai/samples/36674/f96e3f82c4174e3383b501fa660bb5fd/SIST-EN-14399-6-2015.pdf#page=9)

### Item 4.6 continuation. HR slotted countersunk structural bolts

Generate the bolt component defined in EN 14399-7:2018 Figure 1 and Table 2. The recipe covers 137 listed diameter and length combinations across ten thread diameters, including the non-preferred M14 and M18 diameters, with classes 8.8 and 10.9 as metadata. Use the tabulated fully threaded rows, including M14 × 60. The 274 IFC readbacks verified both property selections, overall length, the 90° head, slot, fillet, smooth pitch-diameter thread envelope and runout limits. Keep one M16 × 80 class 10.9 draft. The assembly grip and clamp tables remain a separate work item. [EN 14399-7:2018](https://store.uni.com/en/en-14399-7-2018), [Figure 1](https://cdn.standards.iteh.ai/samples/36675/9bae42e5134e40a689b34c6d8e32e8b6/SIST-EN-14399-7-2018.pdf#page=9), [Table 2 first page](https://cdn.standards.iteh.ai/samples/36675/9bae42e5134e40a689b34c6d8e32e8b6/SIST-EN-14399-7-2018.pdf#page=10), [Table 2 continuation](https://cdn.standards.iteh.ai/samples/36675/9bae42e5134e40a689b34c6d8e32e8b6/SIST-EN-14399-7-2018.pdf#page=11)

### Item 4.6 continuation. HV hexagon fit bolts

Generate the bolt component defined in EN 14399-8:2018 Figure 1 and Table 2. The eight nominal thread sizes cover 136 listed diameter and under-head length combinations, all independently verified through IFC readback. The fit diameter comes from the midpoint of the tabulated b11 limits. It differs from the M-series nominal thread diameter. The single M16 × 80 class 10.9 draft uses a Ø16.795 mm fit diameter, 26.58 mm across flats and a Ø24.9 mm bearing face. CAD includes the head bevel, under-head fillet, fitted section and pitch-diameter thread envelope. [EN 14399-8:2018](https://store.uni.com/en/en-14399-8-2018), [Figure 1](https://cdn.standards.iteh.ai/samples/36676/df18bbc1fc144d7ab990c2262b4a8726/SIST-EN-14399-8-2018.pdf#page=9), [Table 2 first page](https://cdn.standards.iteh.ai/samples/36676/df18bbc1fc144d7ab990c2262b4a8726/SIST-EN-14399-8-2018.pdf#page=10), [Table 2 continuation](https://cdn.standards.iteh.ai/samples/36676/df18bbc1fc144d7ab990c2262b4a8726/SIST-EN-14399-8-2018.pdf#page=11)

### Item 4.6 continuation. HRC cup-head tension control bolts

Generate the manufacturer TCB standard cup-head series to EN 14399-10:2018, with 259 diameter and nominal under-head length combinations across M12, M16, M20, M22, M24, M27, M30 and M36. Each combination generates pre-installation geometry with the bihexagonal spline and installed geometry ending at the modeled shear plane. IFC readback passed for all 518 selections. Keep one M16 × 80 class 10.9 pre-installation draft with a Ø27 mm cup head and 15.5 mm spline extension. The selected crown flat, break-neck and smooth pitch-diameter thread support assembly CAD. Calibrated preload requires physical qualification. [EN 14399-10:2018](https://webstore.ansi.org/preview-pages/DS/preview_M301034CURES.pdf#page=9), [TCB technical drawing](https://www.tcbolts.com/images/downloads/technical/Dimensions-of-Standard-TCBs-to-EN-14399-10.pdf), [TCB length and thread tolerance schedule](https://www.tcbolts.com/images/downloads/technical/Bolt-lengths-and-thread-tolerances-for-standard-TCBs-to-EN-1439910-2018.pdf)

### Item 4.6 continuation. Direct tension indicators

Generate the eight EN 14399-9:2018 Table 2 sizes from M12 to M36 with H8 or H10 designation metadata, selected protrusion count and protrusion height. Keep one M20 H10 draft with a Ø21 mm bore, Ø43.5 mm OD, 3.5 mm body thickness and six 1.2 mm protrusions. Independent IFC readback passed for 80 combinations and checked a closed annulus, bearing dimensions, protrusion spacing and the radial and height limits. CAD uses rectangular protrusions before installation and leaves the optional rim indentations out. Load and compression behaviour require physical qualification. [EN 14399-9:2018](https://store.uni.com/en/en-14399-9-2018), [Figure 1](https://preview.sist.si/sist-preview/59427/2aee5f91d4a54cce80bfcee47fa400b3/SIST-EN-14399-9-2018.pdf#page=11), [Table 2](https://preview.sist.si/sist-preview/59427/2aee5f91d4a54cce80bfcee47fa400b3/SIST-EN-14399-9-2018.pdf#page=12)

### Item 4.6 continuation. Bolt and nut face washers for direct tension indicators

Generate HN nut face washers and HB bolt face washers for the eight sizes in EN 14399-9:2018 Tables 6 and 7. The HN is flat and sized for the threaded portion of the bolt. The HB has two 45° chamfers on the head bearing face. Keep one M20 HB draft with a Ø21.165 mm bore, Ø36.69 mm OD, 4 mm thickness and chamfers of 2.25 mm inside and 1.125 mm outside. All 16 IFC readbacks verified closed annular solids and the selected diameters, thicknesses and chamfer lands. The CAD selects the midpoint of each dimensional limit. [EN 14399-9:2018](https://store.uni.com/en/en-14399-9-2018), [Tables 6 and 7 dimensional reference](https://www.pmaewgroup.com/pages/specifications/bs-en/bs-en-14399-9.html), [Corroborating HB cross-section](https://centeralpich.com/wp-content/uploads/2024/10/BS-EN-14399-9-2009.pdf#page=18)

### Item 4.6 continuation. Square beveled structural washer

The released recipe covers nine inch sizes from 1/2 to 1 1/2 in for both square and clipped-square beveled washers. The single 3/4 in square draft retains its 1.75 in sides, Ø13/16 in bore, 5/16 in mean thickness and 1:6 slope. IFC readback on all 18 selections verified the smooth through-bore, closed mesh, bearing planes, side lengths, and the distance from the bore centre to the clipped edge. The drawing supplies a minimum side and nominal bore, clip distance and mean thickness. The generator selects the minimum side and places the specified clip edge at the thin edge. [ASTM F436/F436M-24](https://store.astm.org/f0436_f0436m-24.html), [Square and clipped-square dimensional drawing](https://www.coburnmyers.com/uploads/f436%20hardened%20washers.pdf#page=2)

The same recipe covers the M12, M14 and M16 beveled forms listed in §1.2.2.2. Select a transverse width across the slope to generate a rectangle with the same 1:6 profile. An additional 30 IFC readbacks verified square metric, clipped metric and extended rectangles across all supported designations. The metric sections use midpoint face dimensions and the tabulated clip limit. The retained inch representative regenerated with identical mesh vertices. [F436/F436M-24 scope](https://store.astm.org/f0436_f0436m-24.html), [Metric beveled washer dimensional reference](https://www.pmaewgroup.com/pages/specifications/astm/astm-f436-f436m.html)

### Item 4.6 continuation. Shape 21 U-bar reinforcement

Generated one BS 8666 Shape 21 U-bar with a nominal Ø12 mm B500B section, outside dimensions A = 300 mm, B = 240 mm and C = 250 mm, and 24 mm inside bend radii. The recipe covers ten diameters between 6 and 50 mm. The three outside dimensions are parameters, and `--inside-radius-mm` can set a larger radius subject to the leg and spacing limits. IFC readback checked all ten sizes at the minimum dimensions, with longer legs, and with an enlarged bend radius, for 30 exports. The receipt gives both the schedule length and the geometric centreline length. [BS 8666:2020](https://landingpage.bsigroup.com/LandingPage/Undated?UPI=000000000030045759), [Collins shape diagrams](https://rebar.co.uk/bs-8666-2020/), [Collins bend dimension tables](https://rebar.co.uk/downloads/Collinsbrochure2024.pdf#page=8)

### Item 4.6 continuation. Shape 11 L-bar reinforcement

Generated a single Ø12 mm B500B representative with a 90° bend, 24 mm inside radius and outside legs A = 300 mm and B = 250 mm. IFC readback checked 30 L-bars across ten diameters, with minimum and larger leg dimensions and selectable radii. For Shapes 11 and 21, the receipt gives the unrounded schedule length, the 25 mm rounded cutting length and the geometric centreline length. A model whose specified mandrel exceeds the standard limit uses Shape 99 in its receipt and derives the cut length from its geometry. [BS 8666:2020](https://landingpage.bsigroup.com/LandingPage/Undated?UPI=000000000030045759), [Collins Shape 11 drawing](https://rebar.co.uk/downloads/Collinsbrochure2024.pdf#page=4), [Bend dimensions](https://rebar.co.uk/downloads/Collinsbrochure2024.pdf#page=8)

### Item 5 continuation. Structural hardware verification

The staged catalogue contains 104 proposals, comprising 100 additions and four changes to existing records. Independent IFC readback passed for all representatives and 198 generated variants. Additional dimension checks passed for all 36 SD1 diameter and length combinations, all nine F436 beveled-washer sizes and all four Shape 21 bar diameters. Regenerated HV and straight F1554 representative meshes matched their existing IFC vertices. Build, sync and Jekyll site checks passed. SQLite and DuckDB agreed on all 104 proposals, with correct raw CAD and preview paths and zero CAD, image or database copies in the site output.

### Item 4.4 continuation. Radial spherical plain bearing

Generated one SKF GE 20 ES representative with separate inner and outer rings, a Ø20 mm bore, Ø35 mm outside diameter, 16 mm inner width, 12 mm outer width and a Ø29 mm spherical inner raceway. The CLI accepts inner-ring tilt within the catalogue limit. IFC readback at +6° for GE 20 ES and −7° for GE 25 ES verified both closed rings, their dimensions and a positive gap between all faceted surfaces. The selected 0.02 mm radial CAD gap supports separated parts. Chamfers, lubrication features and the fracture seam are outside this geometry. [SKF GE 20 ES](https://www.skf.com/us/products/plain-bearings/spherical-plain-bearings-rod-ends/radial/productid-GE%2020%20ES), [SKF GE 25 ES](https://www.skf.com/group/products/plain-bearings/spherical-plain-bearings-rod-ends/radial/productid-GE%2025%20ES), [ISO 12240-1:1998](https://www.iso.org/standard/24243.html)

### Item 4.4 continuation. Open linear ball bearing mounting envelope

Generated one SKF LBCF 20 A open sleeve. The local recipe covers seven SKF diameters. Using the catalogue bore chord and opening angle locates both straight opening faces. IFC readback at 12, 20 and 50 mm verified a closed solid, the open sector, sleeve diameters and length, and the internal span between grooves. Groove depth and width are selected for CAD. Ball rows are recorded as catalogue metadata. [SKF LBCF engineering catalogue, page 28](https://assets.rs-online.com/v1700505195/Datasheets/3568267ce04b93d04753b92fa98656e2.pdf#page=28), [ISO 10285:2007](https://www.iso.org/standard/32465.html)

### Item 4.4 continuation. Round-flange linear ball bushing

Generated one SAMICK LMF20UU mounting envelope with a Ø20 mm working bore, Ø32 × 42 mm sleeve envelope and Ø54 × 8 mm flange. Four Ø5.5 mm through-holes and Ø9.5 × 5.2 mm counterbores use a Ø43 mm bolt circle. The local recipe covers four designations. Independent IFC readback verified all four closed solids, the bore and the four mounting holes at both counterbore depths. The bore represents the shaft interface. Internals and seals are outside the mounting envelope. [SAMICK LMF engineering catalogue, page 77](https://www.bearing.co.il/wp-content/uploads/2025/02/SAMICK-Linear-Bushing-Linear-Motion-System.pdf#page=77)

### Item 5 continuation. Bearing catalogue verification

The staged catalogue contains 107 proposals, comprising 103 additions and four changes to existing records. Independent IFC readback passed for all representatives and 208 generated variants. All seven LBCF sizes and four SAMICK LMF sizes passed dimensional readback. The regenerated THK LM20UU closed bearing matched the existing IFC vertices. Build, sync and Jekyll site checks passed. SQLite and DuckDB returned identical results, all 107 routes and raw asset paths matched, and the site output contained zero CAD, image or database copies.

SKF SI 20 ES and SI 25 ES product drawings give the bore, eye, shank and threaded attachment dimensions for the next rod-end form. The SI 20 ES drawing specifies a Ø20 mm bore, Ø54 mm maximum head, 77 mm shank-end-to-eye-centre distance and M20 × 1.5 female thread. The shank transition needs a defined representation before generation. [SKF SI 20 ES](https://www.skf.com/africa/en/products/plain-bearings/spherical-plain-bearings-rod-ends/rod-ends/productid-SI%2020%20ES), [SKF SI 25 ES](https://www.skf.com/ca/en/products/plain-bearings/spherical-plain-bearings-rod-ends/rod-ends/productid-SI%2025%20ES)

### Item 4.4 continuation. Female spherical rod end

Generated one SKF SI 20 ES representative with a Ø20 mm bore, Ø54 mm eye, 77 mm end-to-eye-centre distance and M20 × 1.5 female attachment. The local recipe also supports SI 25 ES. Independent IFC readback at +6° and −7° verified two closed parts, the spherical interface separation, the blind minor-diameter bore at the specified thread length and both wrench flats. The housing transition and interface clearance are selected CAD geometry. [SKF SI 20 ES](https://www.skf.com/africa/en/products/plain-bearings/spherical-plain-bearings-rod-ends/rod-ends/productid-SI%2020%20ES), [SKF rod-end dimension table](https://www.skf.com/binaries/pub12/Images/0901d19680154a05-06116_1-EN_tcm_12-122020.pdf#page=175), [ISO 12240-4:1998](https://www.iso.org/standard/24246.html)

### Item 4.4 continuation. Male spherical rod end

Generated one SKF SA 20 ES representative with a Ø20 mm bore, Ø54 mm eye, 78 mm end-to-eye-centre distance and 43 mm M20 × 1.5 external thread region. The same generator supports SA 25 ES and adjusts inner-ring tilt. Independent IFC readback at +6° and −7° verified two closed parts, the eye and shank dimensions, the pitch-diameter attachment and housing-to-ring separation. The model uses a simplified housing transition. [SKF SA ES drawings and tables](https://www.skf.com/binaries/pub12/Images/0901d19680154a05-06116_1-EN_tcm_12-122020.pdf#page=180), [ISO 12240-4:1998](https://www.iso.org/standard/24246.html)

### Item 4.3 continuation. Set screw shaft collar

Generated one Ganter GN 705-20-A collar with a Ø20 mm bore, Ø32 mm outside diameter, 14 mm width and a separate M6 × 8 slotted cone-point screw. The local recipe covers five sizes. IFC readback verified two closed parts for every size, the collar and screw dimensions, the radial bore, the cone point, the slot and screw clearance. The CLI controls the screw tip's distance from the shaft bore. Threads use smooth envelopes, and the collar chamfer is selected CAD geometry. [Ganter GN 705 engineering drawing](https://live-katalog.ganternorm.com/pdf/ganter/EN/705.pdf?dispositiontype=attachment), [DIN 705:2019-03](https://www.dinmedia.de/de/norm/din-705/299486658), [ISO 7434:2024](https://www.iso.org/standard/80080.html)

### Item 5 continuation. Rod-end and shaft collar catalogue verification

The staged catalogue contains 110 proposals, comprising 106 additions and four changes to existing records. Independent IFC readback passed for all representatives and 214 generated variants. Catalogue build, sync and Jekyll site generation passed. SQLite and DuckDB returned identical results for all 110 proposals. All model routes and the generated catalogue's CAD, companion, gallery and thumbnail URLs matched the package paths on the raw repository host. The site output contains zero CAD, image or database copies.

The next shaft collar form is the Ganter GN 706.2 one-piece clamp. The dimensioned drawing shows a through-slot, an opposing relief that stops inside the collar, and a tangential DIN 912 cap screw. The thread is a through-hole on sizes from Ø20 through Ø36 mm and a blind hole on sizes Ø42 mm and larger. Use dimensioned catalogue rows for the fit and identify internal dimensions selected for the CAD representation. [Ganter GN 706.2 drawing and table](https://www.elesa-ganter.com/siteassets/PDF/EN/GN%20706.2.pdf#page=2), [Ganter collar construction notes](https://www.ganternorm.com/fileadmin/user_upload/downloads/highlights%20produkt-infos/highlights%20-%20product%20information/stellringe_2020_en.pdf#page=12)

### Item 4.3 continuation. One-piece clamp collar

The `clamp-collar` generator supports five GN 706.2 ST sizes using a reviewed local dimension file. The draft catalogue representative GN 706.2-42-B20-ST has a Ø20 mm bore, Ø42 mm outside diameter, 15 mm width, 3 mm slot and a separate M5 hex socket screw. Independent IFC readback at all five sizes verified the dimensions, slot termination, socket, protrusion limit and two closed solids. Bore-axis intersections confirmed a through-hole at outside diameters 30 and 36 mm and a blind hole at 42, 48 and 55 mm. Screw length, seating location, drill diameters and relief geometry are selected for the CAD assembly. Screw threads are smooth pitch-diameter envelopes. [Ganter GN 706.2 drawing and table](https://www.elesa-ganter.com/siteassets/PDF/EN/GN%20706.2.pdf#page=2), [Ganter construction notes](https://www.ganternorm.com/fileadmin/user_upload/downloads/highlights%20produkt-infos/highlights%20-%20product%20information/stellringe_2020_en.pdf#page=12), [ISO 4762:2004](https://www.iso.org/standard/34460.html)

### Item 4.3 continuation. Two-piece clamp collar

The same `clamp-collar` command now supports five GN 707.2 ST sizes using a separate reviewed dimension file. The draft representative GN 707.2-42-B20-ST uses a Ø20 mm bore, Ø42 mm outside diameter, 15 mm width, 3 mm split and two M5 hex socket screws. IFC readback verified four closed solids at all five sizes, the gap between the independent halves, both screw seats and the through-hole to blind-hole transition for both screws. The one-piece regeneration scripts and receipts matched the prior implementation. Screw lengths and internal hole geometry are selected for assembly CAD. [Ganter GN 707.2 drawing and table](https://www.elesa-ganter.com/siteassets/PDF/EN/GN%20707.2.pdf#page=2), [Through and blind hole definitions](https://www.elesa-ganter.com/siteassets/PDF/EN/GN%20707.2.pdf#page=1)

### Item 5 continuation. Clamp collar catalogue verification

The staged catalogue now contains 112 proposals, comprising 108 additions and four improvements to existing records. Independent IFC readback passed for all representatives and 222 generated variants. Catalogue build, sync and Jekyll site generation passed. Both search engines returned identical results for the 112 proposals. All model routes and the generated catalogue's raw asset URLs matched the package paths. The site output contains zero CAD, image or database copies.

The next locating component is the full-length parallel grooved pin. ISO 8740:1997 Figure 1 and Table 1 show the steel expanded diameters, the stepped commercial lengths and the end geometry. The ISO 8740:2025 preview gives the revised groove and end geometry and identifies changes to the steel and stainless-steel expanded diameters. Use only the dimension table for the implemented edition. ISO 13669:2025 defines the groove and inspection conventions for the current edition. [ISO 8740:1997 preview](https://cdn.standards.iteh.ai/samples/20006/ad2b86ed0ed142379de9de68bd36bdc2/ISO-8740-1997.pdf), [ISO 8740:2025](https://www.iso.org/standard/84083.html), [ISO 13669:2025](https://www.iso.org/standard/84429.html)

### Item 4.3 continuation. Full-length parallel grooved pin

The `parallel-grooved-pin` command implements the steel fit geometry from ISO 8740:1997 for 13 nominal diameters from 1.5 to 25 mm and their published commercial lengths. One Ø6 × 50 mm pin represents the type in the draft catalogue. The free-state model includes three longitudinal 70° flanks with raised lips, a tapered insertion pilot and rounded ends. The recipe records the selected groove depth. Independent IFC readback at both commercial length limits for every diameter verified the overall length, bore-fit envelope, expanded diameter, groove spacing and opening angle, reduced end profiles and a single closed solid. An out-of-range length was rejected before output. [ISO 8740:1997 Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/20006/ad2b86ed0ed142379de9de68bd36bdc2/ISO-8740-1997.pdf#page=3)

The complete ISO 8740:1997 steel range was then exported for all 224 size and length pairs. Export exposed one Sculta tessellation failure at Ø6 × 22 mm. After adjusting the mesh resolution, all 224 pairs reopened with the specified length and expanded diameter as closed IFC solids. The full dimensional checks were repeated at both commercial length limits and the catalogue size.

For the next form, ISO 8744:1997 specifies a full-length taper in the three grooves. Its expanded steel diameter depends on the nominal length as well as the diameter. Figure 1 and Table 1 from the national adoptions provide the groove layout and the length-dependent values. The 2025 edition has different requirements for the end forms and diameter data. [SIST adoption of ISO 8744:1997, Figure 1](https://cdn.standards.iteh.ai/samples/8340/02f806f850624671897ba7eec217447e/SIST-EN-ISO-8744-2001.pdf#page=9), [DIN adoption, Table 1](https://bugel.kz/static/uploads/uploaded_files/standarts/DIN%20EN%20ISO%208744.pdf#page=6), [ISO 8744:2025](https://www.iso.org/standard/84100.html)

### Item 5 continuation. Parallel grooved pin catalogue verification

The staged catalogue contains 113 proposals, comprising 109 additions and four improvements to existing records. Independent IFC readback passed for all representatives and 256 variants in the library audit. The separate grooved pin qualification covered all 224 size and length pairs from the implemented steel dimension file. Catalogue build, sync and Jekyll site generation passed. Both search engines returned identical results for 113 proposals. Model routes and raw asset URLs matched the package paths, with zero copied CAD, image or database assets in the site output.

### Item 4.3 continuation. Full-length taper-grooved pin

The `taper-grooved-pin` command implements ISO 8744:1997 steel dimensions for 13 nominal diameters from 1.5 to 25 mm and 239 commercial diameter and length pairs. The draft representative is Ø6 × 50 mm with a 6.30 mm expanded diameter. For comparison, selecting 55 mm length gives a 6.25 mm expanded diameter at the same nominal size. IFC readback verified closed solids, total length, maximum diameter, three 120°-spaced 70° flanks at the expanded end and progressive expansion at representative sections. The groove depth and small tip flats are selected dimensions for assembly CAD. [ISO 8744:1997](https://www.iso.org/standard/20010.html), [SIST adoption, Figure 1](https://cdn.standards.iteh.ai/samples/8340/02f806f850624671897ba7eec217447e/SIST-EN-ISO-8744-2001.pdf#page=9), [DIN EN ISO 8744:1998-03](https://www.dinmedia.de/de/norm/din-en-iso-8744/3360754)

### Item 4.3 continuation. Half-length taper-grooved pin

The `taper-grooved-pin` command now also implements ISO 8745:1997 steel geometry. The Ø6 × 50 mm draft representative has a 6.35 mm maximum expanded diameter and its three grooves start at Z = 25 mm. All 253 size and length pairs from 1.5 to 25 mm were checked against the dimension table and reopened as closed IFC solids. Readback verified the plain insertion half, the midpoint datum, the overall length, the maximum expanded diameter and the three groove angles at the expanded end. It verified progressive expansion at representative sections. The small tip flats and groove depth are CAD choices. Generation for all 239 full-length pairs produced identical Sculta scripts and geometry metadata after this addition. [ISO 8745:1997](https://www.iso.org/standard/20013.html), [SIST adoption, Figure 1](https://cdn.standards.iteh.ai/samples/8341/92e6729775914890b752f0ec071f8240/SIST-EN-ISO-8745-2001.pdf#page=9)

The next form is the ISO 8741:1997 half-length reverse-taper grooved pin. Its widest groove section is near the midpoint, and the progressive grooves close toward the far end. The dimension table has 244 steel size and length pairs for its 13 diameters. Use its own expanded diameters and groove layout. [ISO 8741:1997 preview](https://cdn.standards.iteh.ai/samples/20007/849747ba62c34259adadf37ea4f4eb07/ISO-8741-1997.pdf#page=3), [DIN adoption, Figure 1 and Table 1](https://bugel.kz/static/uploads/uploaded_files/standarts/DIN%20EN%20ISO%208741.pdf#page=5)

### Item 5 continuation. Taper-grooved pin catalogue verification

The staged catalogue contains 115 proposals, comprising 111 additions and four improvements to existing records. Independent IFC readback passed for all representatives and 324 generated variants in the library audit. Separate range qualification covered all 239 full-length and 253 half-length taper-grooved steel size and length pairs. Both search engines returned identical results for 115 proposals. Catalogue build, sync, Jekyll site generation, model routes and raw asset URL checks passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Half-length reverse-taper grooved pin

The `taper-grooved-pin` command now supports ISO 8741:1997 steel pins. The Ø6 × 50 mm draft representative has a 6.35 mm maximum expanded diameter and a plain insertion half. The grooves start at Z = 25.0 mm, reach full depth at Z = 25.8 mm and close at Z = 49.2 mm. All 244 steel size and length pairs reopened as closed IFC solids with the specified length, expanded diameter, three groove angles at the widest section and a plain section before the far crown. Representative sections verified the progressive closure. The run-in, depth and tip flats are CAD choices. Generation for the 492 existing full-length and half-length taper-grooved pairs produced identical scripts and geometry metadata after this addition. [ISO 8741:1997](https://www.iso.org/standard/20007.html), [DIN adoption, Figure 1 and Table 1](https://bugel.kz/static/uploads/uploaded_files/standarts/DIN%20EN%20ISO%208741.pdf#page=5)

### Item 4.3 continuation. One-third-length centre-grooved pin

The `centre-grooved-pin` command implements the steel dimensions in ISO 8742:1997. The draft representative is Ø6 × 50 mm with 6.30 mm maximum expanded diameter and three closed grooves over the middle 16.67 mm. Independent IFC readback verified all 189 supported size and length pairs, including the nominal body at both ends of the grooved zone, the expanded diameter at the midpoint and three 70° flanks at 120° spacing. Representative sections verified symmetrical expansion and closure. The selected axial blend, groove depth and tip flats provide an assembly CAD representation. Generation for the 736 existing lofted-pin pairs produced identical scripts and geometry metadata after this addition. [ISO 8742:1997](https://www.iso.org/standard/20008.html), [SIST adoption, Figure 1](https://cdn.standards.iteh.ai/samples/8338/3caed82281cb411aa2ee7098056a5691/SIST-EN-ISO-8742-2001.pdf#page=9)

### Item 5 continuation. Reverse-taper and centre-grooved pin catalogue verification

The staged catalogue contains 117 proposals, comprising 113 additions and four improvements to existing records. Independent IFC readback passed for all representatives and 392 variants in the library audit. Separate range qualification covered 244 reverse-taper and 189 one-third-length centre-grooved steel size and length pairs. Both search engines returned identical results for 117 proposals and found both new records by standard designation. Catalogue build, sync, Jekyll site generation, model routes and raw asset URL checks passed. The site output contains zero copied CAD, image or database assets.

The next form is the half-length centre-grooved pin. ISO 8743:1997 Figure 1 places the closed grooves over the middle half, and its Table 1 supplies 189 steel size and length pairs. The French table resolves a cell obscured in the English preview. A Ø6 × 50 mm Sculta prototype reopened as a closed IFC solid and measured Ø6.00 mm at Z = 12.5 and 37.5 mm and Ø6.30 mm at Z = 25 mm. ISO 8743:2026 has its own end geometry, groove tolerances and expanded diameters. [ISO 8743:1997 Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/20009/ba4115e1345d46e1a4489e54066b1511/ISO-8743-1997.pdf#page=3), [French edition Table 1](https://cdn.standards.iteh.ai/samples/20009/a0d7f03af6a44071bc88ec6ffe201793/ISO-8743-1997.pdf#page=5), [ISO 8743:2026](https://www.iso.org/standard/90789.html)

### Item 4.3 continuation. Half-length centre-grooved pin

The `centre-grooved-pin` command implements the steel dimensions of ISO 8743:1997 for 13 diameters and 189 commercial size and length pairs. The Ø6 × 50 mm draft representative has a Ø6.30 mm expanded diameter and three closed grooves over the middle 25 mm. Independent IFC readback verified closed solids, lengths, plain shaft diameters on both sides of the grooves, expanded diameters and groove angles at the centre for the full range. Representative sections verified symmetrical expansion and closure. The selected axial blend, groove depth and tip flats provide an assembly CAD representation. The 925 existing lofted-pin pairs produced identical Sculta scripts and geometry metadata after this addition. [ISO 8743:1997 Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/20009/ba4115e1345d46e1a4489e54066b1511/ISO-8743-1997.pdf#page=3), [French edition Table 1](https://cdn.standards.iteh.ai/samples/20009/a0d7f03af6a44071bc88ec6ffe201793/ISO-8743-1997.pdf#page=5)

### Item 4.3 continuation. Round-head grooved pin

The `round-head-grooved-pin` command implements ISO 8746:1997 steel dimensions for 13 diameters, 80 commercial size and length pairs, and the Type A chamfer point and Type B pilot point. The draft representative is the Ø6 × 30 mm Type A, with a Ø6.30 mm expanded diameter, a Ø10.50 × 3.60 mm round head and an under-head length of 30 mm. IFC readback verified all 160 combinations, including the flat bearing plane, head dimensions, shank and expanded diameters, three 70° flanks at 120° spacing and the selected point shape. The head fits the midpoint of the specified diameter and height ranges. Head curvature, groove depth, transitions and pilot reduction are selected assembly CAD dimensions. [ISO 8746:1997](https://www.iso.org/standard/20014.html), [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/20014/2ef0c167ea0a43b8ad90496c4a44c453/ISO-8746-1997.pdf#page=4)

### Item 5 continuation. Half-length centre and round-head grooved pin catalogue verification

The staged catalogue contains 119 proposals, comprising 115 additions and four improvements to existing records. Independent IFC readback passed for all representatives and 456 variants in the library audit. Local range qualification covered all 189 half-length centre-grooved size and length pairs and 160 round-head size, length and point-form combinations. Both search engines returned identical results for 119 proposals and found both new records by standard designation. Catalogue build, sync, Jekyll site generation, model routes and raw asset URLs passed. The site output contains zero copied CAD, image or database assets.

The next form is the countersunk-head grooved pin. ISO 8747:1997 Figure 1 specifies a 75° nominal cone and an overall length measured from the flat top of the head. Table 1 gives 75 steel diameter and overall-length pairs. A Ø6 × 30 mm Type A Sculta prototype reopened as one closed IFC solid with a 75° cone, a Ø6.30 mm expanded shaft and 30 mm overall length. The 2025 edition has different scope and end geometry. [ISO 8747:1997 Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/20015/691f93c0a7574b2486c1ae35954ced10/ISO-8747-1997.pdf#page=4), [ISO 8747:2025](https://www.iso.org/standard/84103.html)

### Item 4.3 continuation. Countersunk-head grooved pin

The `countersunk-head-grooved-pin` command implements ISO 8747:1997 steel dimensions for 13 diameters, 75 commercial diameter and overall-length pairs, and both point forms. The Ø6 × 30 mm Type A draft representative has a Ø10.50 mm flat head, a 75° countersink and a Ø6.30 mm expanded shaft. The length starts at the flat head face. Independent IFC readback verified all 150 combinations, including closed solid geometry, overall length, head diameter and cone angle, expanded diameter, three 70° flanks at 120° spacing and both point shapes. The groove depth, transitions and pilot reduction are assembly CAD choices. Generation for the 160 existing round-head pairs and point forms produced identical scripts and geometry metadata after this addition. [ISO 8747:1997](https://www.iso.org/standard/20015.html), [Figure 1 and Table 1](https://cdn.standards.iteh.ai/samples/20015/691f93c0a7574b2486c1ae35954ced10/ISO-8747-1997.pdf#page=4)

### Item 4.2 continuation. Disc spring without contact flats

The `disc-spring` command implements 75 Schnorr dimensional rows for DIN EN 16983:2017-09 Series A, B and C, Groups 1 and 2. One B40 spring represents the form, with Ø40 mm outside diameter, Ø20.40 mm bore, 1.50 mm thickness measured normal to the cone, and 2.65 mm free height. The generator changes the cone angle for an assembly deflection and preserves the diameter extrema and normal thickness. IFC readback verified all 75 sizes in the free state, at 75% of travel and at the flat limit. It checked closed solid geometry, the specified height, diameter extrema and normal thickness. The free-state cone has idealized sharp edges. [DIN EN 16983:2017-09](https://www.dinmedia.de/en/standard/din-en-16983/276635494), [Schnorr sectional drawing and series tables](https://www.schnorr-group.com/fileadmin/4_Downloads/Brochures/SCHNORR_Produktbroschuere_EN_2024-02.pdf#page=11)

### Item 5 continuation. Countersunk grooved pin and disc spring verification

The staged catalogue contains 121 proposals, comprising 117 additions and four improvements to existing records. The combined geometry audit covers 121 representatives and 560 variants. The full audit for 120 proposals verified 486 variants. A fresh audit of the disc spring verified its representative and 74 additional size variants. Representative hashes from the full audit matched their current files, and the disc spring implementation leaves the previous geometry branches intact. The catalogue-wide rerun was terminated at the process time limit. Separately, IFC range qualification checked 150 countersunk pin size, length and point-form combinations and 225 disc spring size and deflection combinations. The EN 16983 Tables 4 and 5 resolve a duplicated B90 label in the brochure. Their A90 and B90 designations match the two sourced geometries.

Catalogue build, sync, Jekyll site generation, both search engines, model routes and raw asset URL checks passed. Both search engines returned identical results for 121 proposals and found both new records by standard designation or component name. The site output contains zero copied CAD, image or database assets.

The next form is the Group 3 disc spring with opposing contact flats and reduced stock thickness. Figure 1 and Table 2 of EN 16983:2016 identify its section. The local research dataset has 12 Schnorr series sizes. An A125 Sculta prototype reopened as one closed IFC solid with Ø125 mm outside diameter, Ø64 mm bore, 10.6 mm free height, 7.5 mm reduced thickness and two 0.8333 mm wide contact flats. The width is the handbook's approximate De/150 proportion. [EN 16983 Figure 1 and Table 2](https://cdn.standards.iteh.ai/samples/60822/11938a5eea434ec58d63326f8d396fae/SIST-EN-16983-2017.pdf#page=8), [Schnorr standard dimensional series](https://www.schnorr-group.com/fileadmin/4_Downloads/Brochures/SCHNORR_Produktbroschuere_EN_2024-02.pdf#page=15)

### Item 4.2 continuation. Disc spring with contact flats

The `disc-spring` command now also supports 12 DIN EN 16983 Group 3 sizes across Series A, B and C. The A125 draft representative has an outside diameter of 125 mm, a 64 mm bore, 10.6 mm free height, 8 mm nominal stock thickness, 7.5 mm reduced thickness and 3.1 mm geometric travel. The generator uses the handbook's approximate radial flat width of one 150th of the outside diameter and idealized sharp edges. IFC readback verified all 36 size and deflection combinations in the free state, at 75% of travel and at the flat limit. It checked the closed solid, diameter extrema, height, normal thickness and opposed contact flats. All 225 checked Group 1 and 2 parameter combinations generated identical Sculta scripts and geometry metadata. [DIN EN 16983:2017-09](https://www.dinmedia.de/en/standard/din-en-16983/276635494), [Schnorr Group 3 dimensional tables](https://www.schnorr-group.com/fileadmin/4_Downloads/Brochures/SCHNORR_Produktbroschuere_EN_2024-02.pdf#page=15)

### Item 5 continuation. Group 3 disc spring catalogue verification

The staged catalogue contains 122 proposals, comprising 118 additions and four improvements to existing records. A fresh audit verified the A125 representative and 11 additional sizes. The existing 121 representative IFC hashes matched the prior audit. The combined report covers 122 representatives and 571 variants. Catalogue build, sync and Jekyll site generation passed. Both search engines returned matching results for all 122 proposals. Generated routes and raw links matched their model packages, with zero copied CAD, image or database assets in the site output.

### Item 4.4 continuation. Four-slot KM bearing locknut

The `bearing-locknut` command implements the 21 SKF size rows from KM 0 through KM 20 for DIN 981:2009-06. One KM 5 represents the series. It has an M25 × 1.5 thread, a 38 mm outside diameter, a 32 mm clamp face, a 7 mm axial width and four 5 mm wide by 2 mm deep axial slots. The thread uses a smooth pitch-diameter bore and the body has the 30° clamp-face bevel. Headless Sculta exports reopened as single closed IFC solids at all 21 sizes. Independent readback verified both outside diameters, axial width, pitch-diameter bore, bevel and the location, depth and width of all four slots. The dimensional evidence is SKF Rolling Bearings table 16.5, page 1316. [DIN 981:2009-06](https://www.dinmedia.de/en/standard/din-981/116123795), [ISO 2982-2:2013, Figure 1](https://cdn.standards.iteh.ai/samples/60131/2bed11d72c124431904bc8505debd322/ISO-2982-2-2013.pdf#page=6)

The next form is the MB lockwasher, with a straight inner tab for the shaft keyway and a ring of inclined outer tabs. Verify the inner tab width, tip-to-bore dimension, ring and tab diameters, sheet thickness, outer tab count and angle. For installed geometry, check one bent tab against the paired KM slot. [DIN 5406:2011-04](https://www.dinmedia.de/en/standard/din-5406/138095106), [ISO 2982-2:2013](https://www.iso.org/standard/60131.html)

### Item 5 continuation. Bearing locknut catalogue verification

The staged catalogue contains 123 proposals, comprising 119 additions and four improvements to existing records. A fresh audit verified the KM 5 and 20 other sizes. All 122 previously audited representative IFC files retained their hashes. The combined report covers 123 representatives and 591 variant checks. Catalogue build, sync and Jekyll site generation passed. SQLite and DuckDB returned identical results for 123 proposals. Generated routes and raw links matched their model packages, with zero copied CAD, image or database assets in the site output.

### Item 4.4 continuation. MB bearing lockwasher and extended KM range

The `bearing-lockwasher` command implements all 38 straight-inner-tab MB designations in the English NSK Bearing Replacement Guide. The generator produces the free state, including the flat ring, inward shaft-keyway tab and outward tabs formed to 25°. One MB 5 represents the series. It has a 25 mm bore, 32 mm root diameter, 42 mm outside diameter, 1.25 mm sheet thickness, a 5 mm inner tab with 23 mm clear span and 13 outer tabs of 5 mm width. Independent IFC readback verified closed geometry, bore and ring dimensions, inner-tab width and clear span, outer-tab count, width, angle and normal sheet thickness at all 38 sizes. Bend edges use an idealized sharp geometry. [DIN 5406:2011-04](https://www.dinmedia.de/en/standard/din-5406/138095106), [ISO 2982-2:2013, Figure 2](https://cdn.standards.iteh.ai/samples/60131/7e2215be2cdb4b2cb2517a465917c187/ISO-2982-2-2013.pdf#page=7), [NSK MB series dimensions](https://www.nsk-literature.com/en/bearing-replacement-guide/offline/download.pdf#page=254)

The paired KM dataset now covers 38 designations through KM 40. The 17 additional sizes passed the same IFC dimensional checks as the original 21. The KM 5 representative retained its hash. The 38 MB and KM pairs share nominal bore and thread designations. Each nominal tab width equals the corresponding KM slot width and each tab is thinner than the nominal slot depth. These checks cover nominal dimensions. An installed model would need a bend path and toleranced slot clearance. [SKF KM series dimensions, Table 25.1](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf#page=1106)

### Item 5 continuation. MB lockwasher catalogue verification

The staged catalogue contains 124 proposals, comprising 120 additions and four improvements to existing records. Independent IFC readback covers 124 representatives and 645 variants. The MB 5 is the single added proposal. The site build and sync passed. Both search engines returned identical results for 124 proposals. Generated routes and raw links matched their model packages, with zero copied CAD, image or database assets in the site output.

The next retaining component is the HM eight-slot bearing locknut for an MS locking clip. ISO 2982-2:2013 Figure 3 specifies the layout. SKF Table 25.3 gives the trapezoidal thread, slot dimensions, clamp diameter, fixing-hole pitch diameter and matching clip for each size. The fixing-hole pattern and its thread depths need section evidence before they can be modelled. [ISO 2982-2:2013, Figure 3](https://cdn.standards.iteh.ai/samples/60131/7e2215be2cdb4b2cb2517a465917c187/ISO-2982-2-2013.pdf#page=8), [SKF Table 25.3](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf#page=1110)

### Item 4.4 continuation. Eight-slot HM bearing locknut

The `bearing-locknut` command now implements all 39 clip-locking HM designations from GOST 8530-90 Table 4. The HM 3044 draft uses the GOST Ø230 mm hole circle and eight M6 holes with 10 mm of usable thread length. It has a Tr 220 × 4 main thread, Ø260 mm outside diameter, Ø242 mm clamp face, 30 mm width and eight 20 mm wide by 9 mm deep slots. The model uses smooth pitch-diameter envelopes, flat-bottom clip holes sized to usable thread length and a 30° clamp-face bevel. The GOST hole circle governs this record. SKF's HM 3044 has a Ø229 mm hole circle. [GOST 8530-90 Figure 2 and Table 4](https://files.stroyinf.ru/Data/107/10756.pdf#page=9), [SKF Table 25.3](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf#page=1110)

Independent IFC readback verified all 39 closed solids, including outside and clamp diameters, overall width, bore and all eight slot and blind-hole dimensions. All 38 existing DIN 981 KM sizes produced identical Sculta scripts and geometry metadata after this change.

### Item 5 continuation. Eight-slot locknut catalogue verification

The staged catalogue contains 125 proposals, comprising 121 additions and four improvements to existing records. The combined geometry audit covers 125 representatives and 683 variants. A fresh audit verified HM 3044 and 38 alternate designations, and all 124 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 125 entries, model routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next retaining component is the MS locking clip. GOST 8530-90 Figure 5 and Table 7 give the clip section and width, height, length, hole diameter and wall thickness. Table 11 maps the clips to locknuts and hardware. ISO 2982-2:2013 Figure 4 defines the clip and bolt assembly. [GOST 8530-90 Figure 5 and Table 7](https://files.stroyinf.ru/Data/107/10756.pdf#page=18), [ISO 2982-2:2013 Figure 4](https://cdn.standards.iteh.ai/samples/60131/7e2215be2cdb4b2cb2517a465917c187/ISO-2982-2-2013.pdf#page=9)

### Item 4.4 continuation. MS bearing locking clip

The `bearing-locking-clip` command implements 39 GOST 8530-90 MS designations. MS 3044 is the single draft representative. It has a 20 mm width, 13.5 mm inside span, 12 mm axial height, 7 mm bolt clearance hole and 4 mm wall thickness. The section uses the ISO Figure 4 orientation with idealized outside bend radii and square inside corners. The companion designation is HM 3044 and the specified bolt is M6 × 12. The bolt designation is included in the generation metadata. Independent IFC readback verified all 39 closed solids and the clip width, inner span, height, stock thickness and bore. It also checked the nominal clip width against the paired nut slot, bolt clearance and radial leg position at the clip hole centre. [GOST 8530-90 Figure 5 and Table 7](https://files.stroyinf.ru/Data/107/10756.pdf#page=18), [GOST 8530-90 Table 11](https://prikladmeh.ru/Standart/8530-90.pdf#page=29), [ISO 2982-2:2013 Figure 4](https://cdn.standards.iteh.ai/samples/60131/7e2215be2cdb4b2cb2517a465917c187/ISO-2982-2-2013.pdf#page=9)

GOST Table 7 labels its final row MS 31/710. Table 11 names the corresponding clip MS 30/710, and SKF identifies the Table 7 dimensions as MS 30/710. The dataset uses MS 30/710 and records the discrepancy in the source field. [SKF Table 25.4](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf#page=1112)

### Item 5 continuation. MS locking clip catalogue verification

The staged catalogue contains 126 proposals, comprising 122 additions and four improvements to existing records. The combined geometry audit covers 126 representatives and 721 variants. The new audit covers MS 3044 and 38 alternate designations. All 125 earlier representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 126 entries, model routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next retaining component is the DIN 6799 E-clip. DIN 6799:2026-05 supersedes the 2017-06 edition. Confirm which edition the usable dimension tables represent before assigning a standard to the dataset. Capture the free-state opening, installed diameter limit, groove dimensions, stock thickness and three-point contact geometry. [DIN 6799:2026-05](https://www.dinmedia.de/en/standard/din-6799/399915336)

### Item 4.3 continuation. Radial E-clip

The `e-clip` command implements all 18 Rotor Clip DE designations from a nominal 0.8 mm groove through 30 mm. It generates an idealized free outline and a nominal seated assembly outline. One DE-6 in the free state represents the type. It has a 5.26 mm opening, 11.80 mm outside diameter and 0.70 mm sheet thickness. Its nominal 6 mm groove has a 0.74 mm minimum width and applies to shafts from 7 to 9 mm. The three prong contacts in the seated state lie on the nominal groove circle. The shape stays within the 12.30 mm installed clearance for DE-6. Prong and pocket details are selected CAD geometry. DIN Media's 2026 amendment notice lists no geometry changes from the 2017 edition. [DIN 6799:2026-05 amendment notice](https://www.dinmedia.de/de/norm/din-6799/399915336), [Rotor Clip DE dimensional sheet](https://www.rotorclip.com/wp-content/uploads/2023/06/de.pdf#page=1)

Independent IFC readback verified all 36 size and state combinations for closed geometry, thickness, prong count and contact locations. For free shapes it checked opening and outside diameter, and for seated shapes it measured the inner edges against the nominal groove and verified the installed diameter limit. Unsupported sizes were rejected before export.

### Item 5 continuation. E-clip catalogue verification

The staged catalogue contains 127 proposals, comprising 123 additions and four improvements to existing records. The combined geometry audit covers 127 representatives and 756 variants. The new audit covers the free DE-6 and 35 size and state alternatives. All 126 previously audited representatives retained their IFC hashes. Build, sync and Jekyll site generation passed. Both search engines returned identical results for 127 proposals. Generated routes and raw links matched their model packages, with zero copied CAD, image or database assets in the site output.

The next retaining component is the external round-wire snap ring. Seeger sheet 53 gives the current DIN 9925 range with free inside diameter, wire diameter, gap, groove diameter and groove radius. DIN 9925 editions replaced DIN 7993 Type A. Use the current data for the small-size wire and groove dimensions, which changed when the standards split. [DIN 9925:2019-12](https://www.dinmedia.de/en/standard/din-9925/309236176), [DIN 9925:2016-11 amendment notice](https://www.dinmedia.de/de/norm/din-9925/262489277), [Seeger sheet 53](https://www.seeger-orbis.com/fileadmin/assets/pdf_datenblaetter/datenblatt_seeger-ringe_Sprengringe_9925_9926_Wellen.pdf)

### Item 4.3 continuation. External round-wire shaft snap ring

The `wire-snap-ring` command implements all 40 Seeger RW sizes from RW 4 to RW 125 for DIN 9925:2019-12. RW 20 is the single draft representative. It has a 17.70 mm free inside diameter, 2 mm wire and approximately 3 mm between the end faces. The seated state fits an 18 mm nominal groove on a 20 mm shaft, with a stated groove section radius of 1.10 mm. The generator selects the published upper free inside diameter, uses a planar centreline and retains its length as the ring expands to the groove. The IFC approximation uses a swept circular section and flat cut ends. Independent IFC readback verified all 80 size and state combinations for closed geometry, a circular wire section, diameters within 0.001 mm, approximate free opening and preserved length. [DIN 9925:2019-12](https://www.dinmedia.de/en/standard/din-9925/309236176), [Seeger shaft-ring sheet 53](https://www.seeger-orbis.com/fileadmin/assets/pdf_datenblaetter/datenblatt_seeger-ringe_Sprengringe_9925_9926_Wellen.pdf)

### Item 5 continuation. Round-wire shaft ring catalogue verification

The staged catalogue contains 128 proposals, comprising 124 additions and four improvements to existing records. The combined geometry audit covers 128 representatives and 835 variants. A fresh package audit verified RW 20, and independent dimensional readback verified the 79 other size and state combinations. All 127 earlier representative IFC hashes matched. Build, sync and Jekyll site generation passed. Both search engines returned identical results for 128 proposals. Generated routes and raw links matched their model packages, with zero copied CAD, image or database assets in the site output.

The next retaining component is the DIN 9926 internal round-wire bore snap ring. Seeger sheet 54 specifies 37 sizes from RB 7 to RB 125, including free outside diameter, bore groove diameter and opening. Use the DIN 9926 data for both 7 and 8 mm bores because their wire and resulting dimensions changed when DIN 7993 Type B was superseded. [DIN 9926:2019-12](https://www.dinmedia.de/en/standard/din-9926/309236834), [DIN 9926:2016-11 amendment notice](https://www.dinmedia.de/de/norm/din-9926/262490032), [Seeger bore-ring sheet 54](https://www.seeger-orbis.com/fileadmin/assets/pdf_datenblaetter/datenblatt_seeger-ringe_Sprengringe_9925_9926_Bohrungen.pdf)

### Item 4.3 continuation. Internal round-wire bore snap ring

The `wire-snap-ring` command now also implements all 37 Seeger RB sizes from RB 7 to RB 125 for DIN 9926:2019-12. The free RB 20 draft has a 22.30 mm outside diameter, 2 mm wire and approximately 10 mm between the outer edges of the cut ends. It seats in a 22 mm nominal groove in a 20 mm bore. The generator selects the published lower free outside diameter and preserves planar wire centreline length as the ring compresses into the nominal groove. Independent IFC readback verified all 74 size and state combinations for closed topology, a circular wire section, diameters within 0.001 mm, the approximate free opening and preserved length. All 80 DIN 9925 shaft-ring cases reproduced their prior Sculta scripts and geometry metadata. [DIN 9926:2019-12](https://www.dinmedia.de/en/standard/din-9926/309236834), [Seeger bore-ring sheet 54](https://www.seeger-orbis.com/fileadmin/assets/pdf_datenblaetter/datenblatt_seeger-ringe_Sprengringe_9925_9926_Bohrungen.pdf)

### Item 5 continuation. Round-wire bore ring catalogue verification

The staged catalogue contains 129 proposals, comprising 125 additions and four improvements to existing records. The combined geometry audit covers 129 representatives and 908 variants. A fresh package audit verified RB 20, and independent dimensional readback verified the 73 other size and state combinations. All 128 earlier representative IFC hashes matched. Build, sync and Jekyll site generation passed. Both search engines returned identical results for 129 proposals. Generated routes and raw links matched their model packages, with zero copied CAD, image or database assets in the site output.

The next construction component is the EN 912 Type A1 timber ring connector. Annex A defines seven sizes and the rounded cross-section. Check the diameter datum, height, maximum thickness and outer face radius before exporting one representative. [DIN EN 912:2011-09](https://www.dinmedia.de/en/standard/din-en-912/143104385), [EN 912 Annex A](https://cdn.standards.iteh.ai/samples/35162/6375f6498e5c4981b38e608bcc8b7600/SIST-EN-912-2012.pdf#page=11)

### Item 4.6 continuation. Closed Type A1 timber ring connector

The `timber-ring-connector` command implements all seven EN 912:2011 Annex A Type A1 sizes. The A1 65/30 draft representative has a 65 mm maximum outside diameter, 30 mm height, 5 mm mid-height section thickness and a 50 mm radius on each curved face. The material designation is EN AC-AlSi9Cu3(Fe). The generator uses flat end lands to preserve the specified section dimensions. The A1 128/45 nominal arcs overlap at the ends. For that size the generator uses 44.5 mm height, 8.5 mm thickness and 60.5 mm face radius, all within the published ±0.5 mm. The exact selected dimensions are carried in the receipt alongside the nominal values. Independent IFC readback verified all seven closed solids, diameters, heights, section thicknesses, both face radii and end-land locations. [EN 912 Figure A.1](https://cdn.standards.iteh.ai/samples/35162/6375f6498e5c4981b38e608bcc8b7600/SIST-EN-912-2012.pdf#page=10), [EN 912 Table A.1](https://cdn.standards.iteh.ai/samples/35162/6375f6498e5c4981b38e608bcc8b7600/SIST-EN-912-2012.pdf#page=11)

### Item 5 continuation. Timber ring catalogue verification

The staged catalogue contains 130 proposals, comprising 126 additions and four improvements to existing records. The combined geometry audit covers 130 representatives and 914 variants. A fresh audit verified the A1 65/30 and all six alternate sizes, and the 129 prior representative IFC hashes matched. Build, sync and Jekyll site generation passed. Both search engines returned identical results for 130 proposals. Generated routes and raw links matched their model packages, with zero copied CAD, image or database assets in the site output.

The next construction component is the EN 912 Type A2 split timber ring. Figure A.2 and Table A.2 specify one nominal 64 mm designation with a 72 mm actual outside diameter and a 9 mm long tongue. A local Sculta prototype reopened as one closed IFC solid with the 6.5 mm tongue height and 7 mm slot height. Model the rounded strip corners and report the selected side clearance for the interlock. [EN 912 Figure and Table A.2](https://cdn.standards.iteh.ai/samples/35162/6375f6498e5c4981b38e608bcc8b7600/SIST-EN-912-2012.pdf#page=12)

### Item 4.6 continuation. Parallel-sided Type A2 timber ring connector

The `timber-ring-connector` command now generates the Type A2 64 split ring in EN 912:2011 Annex A. The one specified size has a 72 mm actual outside diameter, 19 mm height and 4.1 mm thickness. The interlock has a 9 mm tongue length, 6.5 mm tongue height and 7 mm slot height. The generator uses a selected 0.25 mm tangential clearance and 1 mm strip edge radius. Independent IFC readback verified a single closed solid, the strip and interlock dimensions, and the rounded strip corners. All seven A1 sizes reproduced identical Sculta scripts and geometry metadata. [EN 912 Figure and Table A.2](https://cdn.standards.iteh.ai/samples/35162/6375f6498e5c4981b38e608bcc8b7600/SIST-EN-912-2012.pdf#page=12)

### Item 5 continuation. A2 split timber ring catalogue verification

The staged catalogue contains 131 proposals, comprising 127 additions and four improvements to existing records. The combined geometry audit covers 131 representatives and 914 variants. A2 64 is the only Table A.2 designation. The fresh A2 audit passed and all 130 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 131 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the EN 912 Type A3 split ring. Table A.3 specifies the nominal 64 and 102 mm sizes. Reuse the tongue-and-slot cut, with the distinct double-bevelled body, straight central band and rounded milled end edges defined by Figure A.3. [EN 912 Figure A.3](https://cdn.standards.iteh.ai/samples/35162/6375f6498e5c4981b38e608bcc8b7600/SIST-EN-912-2012.pdf#page=13), [EN 912 Table A.3](https://standards.iteh.ai/catalog/standards/sist/bce3f67c-d019-4d4e-8357-ae7bfa9cdb09/sist-en-912-2012)

### Item 4.6 continuation. Double-bevelled Type A3 timber ring connector

The `timber-ring-connector` command now generates both Type A3 designations in EN 912:2011 Annex A. The A3 102 draft has a 112 mm outside diameter, 25.4 mm height and 4.9 mm thickness. It has an 8.3 mm straight central band, 1.7 mm milled edge radii and a 9 mm long, 8.3 mm high tongue in a 9 mm high slot. The bevels meet the rounded ends tangentially. The generator uses a selected 0.25 mm tangential clearance at the interlock. Independent IFC readback verified both designations as closed solids with the specified section and interlock dimensions. All eight A1 and A2 cases reproduced identical Sculta scripts and geometry metadata. [EN 912 Figure A.3](https://cdn.standards.iteh.ai/samples/35162/6375f6498e5c4981b38e608bcc8b7600/SIST-EN-912-2012.pdf#page=13), [EN 912 Table A.3](https://standards.iteh.ai/catalog/standards/sist/bce3f67c-d019-4d4e-8357-ae7bfa9cdb09/sist-en-912-2012)

### Item 5 continuation. A3 split timber ring catalogue verification

The staged catalogue contains 132 proposals, comprising 128 additions and four improvements to existing records. The combined geometry audit covers 132 representatives and 915 variants. The A3 102 and alternate A3 64 passed, and all 131 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 132 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the EN 912 Type A4 grey cast iron ring. Table A.4 gives eight sizes. Ø60 is closed, and the other sizes have a 45° V interlock and a specified cut width. Use the sectional drawing to resolve the curved wall and cut-width datums. [EN 912 Table A.4](https://www.iteh.eu/catalog/standards/cen/ad0a4962-a502-4775-8b32-19ba89717732/en-912-2011), [Timber connector sectional sketches, Figure 5.2](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=74)

### Item 4.6 continuation. Type A4 grey cast iron timber ring

The `timber-ring-connector` command now generates all eight Type A4 sizes in EN 912:2011 Annex A. The A4 100 draft has a 100 mm outside diameter, 26 mm height, 7 mm mid-height wall thickness and a 60 mm radius on each curved face. It has a 45° V interlock and a 2 mm tangentially measured cut. The public Table A.4 gives the cut width, and the published sectional sketch confirms the V shape. The width direction in the normative drawing remains unverified, so the dataset records the tangential measurement as a CAD interpretation. The Ø60 size is modeled closed as specified. Independent IFC readback verified all eight solids, their outside diameters, heights, wall thicknesses, both face radii and, where applicable, the modeled cut angle and width. All ten Type A1 through A3 scripts and geometry receipts were identical to the earlier version. [EN 912 Table A.4](https://standards.iteh.ai/catalog/standards/sist/bce3f67c-d019-4d4e-8357-ae7bfa9cdb09/sist-en-912-2012), [Timber connector sectional sketches, Figure 5.2](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=74)

### Item 5 continuation. A4 cast timber ring catalogue verification

The staged catalogue contains 133 proposals, comprising 129 additions and four improvements to existing records. The combined geometry audit covers 133 representatives and 922 variants. The A4 100 and seven alternate sizes passed, and all 132 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 133 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the EN 912 Type A5 rectangular-section steel ring with a V interlock. Table A.5 gives nine dimension rows. Use the rectangular section and document the modeled seam angle and width separately from the table dimensions. [EN 912 Table A.5](https://standards.iteh.ai/catalog/standards/sist/bce3f67c-d019-4d4e-8357-ae7bfa9cdb09/sist-en-912-2012)

### Item 4.6 continuation. Rectangular-section Type A5 timber ring

The `timber-ring-connector` command now generates all nine Type A5 sizes in EN 912:2011 Annex A. The A5 152 draft has a 152 mm outside diameter, 30 mm height and 6 mm rectangular strip thickness. The material designation is S235JRG1 hot-rolled steel strip. The generator uses a selected 45° flank angle and 2 mm tangential opening for the V interlock. Independent IFC readback verified all nine closed solids, the rectangular sections and the modeled V interlocks. All 18 prior Type A1 through A4 generation scripts and geometry receipts matched. [EN 912 Table A.5](https://standards.iteh.ai/catalog/standards/sist/bce3f67c-d019-4d4e-8357-ae7bfa9cdb09/sist-en-912-2012), [Timber connector sectional sketches, Figure 5.2](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=74)

### Item 5 continuation. A5 steel timber ring catalogue verification

The staged catalogue contains 134 proposals, comprising 130 additions and four improvements to existing records. The combined geometry audit covers 134 representatives and 930 variants. The A5 152 and eight alternate sizes passed, and all 133 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 134 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

Type A6 remains in research. The public handbook shows single- and double-trapezoid sections and describes the 60° V cut. Obtain the Annex A.6 dimensions for the individual cross-sections before implementing that form. In parallel within the construction family, Type B2 is a pressed shear plate with one peripheral flange, a central bolt hole and two smaller holes. The handbook gives the nominal size 67 and 66.7 mm actual diameter. Check the ring section and small-hole placements against a dimensioned B2 drawing. [EN 912 Type A6 and B2 descriptions](https://www.baunormenlexikon.de/norm/din-en-912/1426d953-62e6-45e7-b341-2abbc4bb9c3c), [Timber connector dimensions, Table 5.4](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=78)

### Item 4.6 continuation. Pressed Type B2 timber shear plate

The `timber-shear-plate` command generates the B2 67 pressed steel connector. Table 5.4 gives the 66.7 mm outside diameter, 20.5 mm bolt hole, 10.7 mm height and 4.4 mm thickness for the web and flange. Figure 5.3 depicts the curved flange and opposed nail holes. The 2 mm inside bend radius, 4 mm nail-hole diameter and 41.5 mm hole spacing are CAD estimates. Independent IFC readback verified all listed and modeled dimensions, three through holes and one closed solid. Regenerating the representative reproduced identical mesh vertices and faces. [EN 912 Annex B](https://standards.iteh.ai/catalog/standards/sist/bce3f67c-d019-4d4e-8357-ae7bfa9cdb09/sist-en-912-2012), [Figure 5.3](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=77), [Table 5.4](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=78)

### Item 5 continuation. B2 catalogue verification

The staged catalogue contains 135 proposals, comprising 131 additions and four improvements to existing records. The combined geometry audit covers 135 representatives and 930 variants. All 134 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 135 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is Type B1, a cast aluminium shear plate with the cylindrical hub and flange on opposite faces. Compare the six rows in the DIN 1052 draft Table V.15 with the EN 912 dimensions before modeling. The draft's sectional drawing and table give the hub diameter, countersink depth, screw-hole spacing and flange radius. Review their datums and verify the corresponding features in the exported IFC. [E DIN 1052 Table V.15 and Figure V.2](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=194), [EN 912 Figures and principal dimensions](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=77)

### Item 4.6 continuation. Cast Type B1 timber shear plate

The `timber-shear-plate` command now generates six Type B1 sizes from Ø65 to Ø190. The B1 128 draft has a Ø13 mm bolt hole, a Ø45 mm hub rising 10 mm above the plate, an overall height of 32.5 mm and a Ø120 mm flange tip. It has two Ø6.5 mm screw holes at 74 mm spacing with 90° countersinks. The Ø128 draft uses a 65.28 mm modeled outside flange radius to preserve the shoulder and tip diameters. The earlier DIN draft gives an approximate radius of 60 mm. The generator interpolates the underside and inside flange profile from the sectional drawing. For B1 160, the local dimension recipe uses 5.5 mm minimum web thickness from the handbook. The DIN draft gives 4.5 mm. Independent IFC readback verified all six closed solids, the envelope, hub, web, outside flange radius and screw hole geometry. Type B2 produced the same generator script and geometry metadata as before. [Egoin Table 5.4](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=78), [E DIN 1052 Figure V.2 and Table V.15](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=194), [Table V.15 continuation](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=195)

### Item 5 continuation. B1 catalogue verification

The staged catalogue contains 136 proposals, comprising 132 additions and four improvements to existing records. The combined geometry audit covers 136 representatives and 935 variants. All 135 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 136 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the 102 mm Type B3 malleable iron plate. Its hub and flange project from the same face, and the handbook section shows two opposed nail slots. Check the pocket layout and slot dimensions against the EN 912 drawing. The ASTM D5933 cast iron 4-inch form has an independently specified geometry and provides a candidate for a separate recipe. [EN 912 Type B3 sections and dimensions](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=77), [ASTM D5933-19](https://www.astm.org/d5933-19.html)

### Item 4.6 continuation. Cast Type B3 timber shear plate

The `timber-shear-plate` command now generates the Type B3 102 plate. It has a 102 mm outside diameter, 15.7 mm overall height, Ø20.5 mm bolt hole, 5 mm web and 6 mm flange. The same-face hub and flange, four lightening apertures and two nail slots follow Figure 5.3. The supplementary dimensions are CAD estimates. The apertures and slots retain a selected 0.5 mm web land at the flange. Independent IFC readback verified one closed solid, the dimensions, and all seven through openings on the representative and a fresh export. All B1 and B2 scripts and geometry metadata matched the previous revision. [Egoin Figure 5.3](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=77), [Egoin Table 5.4](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=78)

### Item 5 continuation. B3 catalogue verification

The staged catalogue contains 137 proposals, comprising 133 additions and four improvements to existing records. The combined geometry audit covers 137 representatives and 935 variants. All 136 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 137 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is Type B4, a grey cast iron plate with a curved peripheral flange. Table 5.4 gives six nominal sizes and notes optional Ø21 mm bores for the Ø140 and Ø160 plates. Lignum Figure 2 identifies the radius datum on both flange faces and the thickness datums. Check Annex B.4 for radii and use the cross-section to set the end lands. Figure 1 in the same source also shows the Type A4 gap dimension in plan along the tangent at the split, supporting the existing model's tangential convention. [Lignum Figures 1 and 2](https://lignumdata.s3.eu-west-1.amazonaws.com/HBT2_pdf/1378393658final776.pdf#page=1), [Egoin Table 5.4](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=78)

### Item 4.6 continuation. Curved-flange Type B4 timber shear plate

The `timber-shear-plate` command now generates all six documented Type B4 sizes from Ø80 to Ø180 and the optional Ø21 mm bores for the Ø140 and Ø160 plates. The single B4 140 draft has a Ø71 mm bore, 22.5 mm overall height and 9 mm web thickness. The peripheral flange uses opposed circular arcs centered at the web midplane as shown in Lignum Figure 2. The CAD radii are estimated at 0.55 times the outside diameter and require confirmation against EN 912 Table B.4. The estimated radius is 77 mm for the representative. Independent IFC readback verified all eight closed solids, the bores, plate thickness, height, outside diameters, curvature of both flange faces and the tip lands. All earlier Type B scripts and geometry metadata matched. [Lignum Figure 2](https://lignumdata.s3.eu-west-1.amazonaws.com/HBT2_pdf/1378393658final776.pdf#page=1), [Egoin Table 5.4](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=78)

The next construction component is the EN 912 Type C1 double-sided toothed plate. The university source gives seven diameter and height rows, bore sizes, all tooth counts and the heights of the inner teeth. The earlier DIN draft also shows tooth distribution and the sheet thickness datums. Model alternating triangular teeth around the outer edge, add the inner teeth where specified, and verify that each tooth joins the web as a single solid. [University of Salamanca Table 3-30 and Figure 3-44](https://gredos.usal.es/bitstream/10366/128848/1/DIM_Dom%C3%ADnguezLorenzoM_Estructurasmadera.pdf#page=134), [E DIN 1052 Table V.16 and Figure V.3](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=196)

### Item 5 continuation. B4 catalogue verification

The staged catalogue contains 138 proposals, comprising 134 additions and four improvements to existing records. The combined geometry audit covers 138 representatives and 942 variants. All 137 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 138 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.6 continuation. Double-sided Type C1 toothed timber plate

The `timber-toothed-plate` command now generates seven EN 912 Type C1 sizes from Ø50 to Ø165, each with optional nail holes. The C1 95 is the single draft representative. It has a 24 mm overall height, 1.35 mm sheet thickness, Ø33 mm minimum clear bore, 24 alternating outer teeth and 12 alternating inner teeth. The triangular teeth project at 90° to the sheet. The CAD model uses sharp bends, selected tooth base widths and perimeter root diameters, and a polygonal bore sized by its inscribed clearance. Nail-hole spacing and diameter are CAD selections. Independent IFC readback verified all 14 size and nail-hole combinations, including one connected solid, the tooth counts on both faces, sheet thickness at the tips, alternating direction, height, outside diameter and clear bore. [University of Salamanca Table 3-30 and Figure 3-44](https://gredos.usal.es/bitstream/10366/128848/1/DIM_Dom%C3%ADnguezLorenzoM_Estructurasmadera.pdf#page=134), [E DIN 1052 Table V.16 and Figure V.3](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=196)

### Item 5 continuation. C1 catalogue verification

The staged catalogue contains 139 proposals, comprising 135 additions and four improvements to existing records. The combined geometry audit covers 139 representatives and 955 variants. All 138 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 139 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the Type C2 single-sided toothed plate. Table G.17 records the supported diameters, bolt-hole options, flange projection and tooth dimensions. Review the drawing's collar and inner tooth datums before extending the generator. [DIN 1052 Table G.17 and Figure G.4](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=23)

### Item 4.6 continuation. Single-sided Type C2 toothed timber plate

The `timber-toothed-plate` command now generates all 20 documented Type C2 diameter and bore combinations from Ø50 through Ø117. The single C2 95 draft has a Ø20.4 mm minimum clear bore, a collar 4 mm high from the plate underside, 12 exterior teeth and six interior teeth on a Ø49 mm bend circle. The inner tooth height, sharp bends, punch lengths, tooth bases, perimeter roots and nail-hole dimensions are CAD selections. Independent IFC readback verified all 20 closed solids, the tooth counts and direction, tooth thickness, collar height, envelope, clear bores, nail holes and inner punch openings where applicable. All 14 Type C1 cases retained their prior scripts and geometry metadata. [Egoin Table 5.7](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=80), [DIN 1052 Figure G.4 and Table G.17](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=23)

### Item 5 continuation. C2 catalogue verification

The staged catalogue contains 140 proposals, comprising 136 additions and four improvements to existing records. The combined geometry audit covers 140 representatives and 974 variants. All 139 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 140 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the Type C3 oblong double-sided plate. Its 73 × 130 mm planform uses separate rows of high and short teeth. Check the end geometry, the position and diameters of the three holes, and the difference between the table headings and the total count in the text. [DIN 1052 Figure G.5](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=24), [Table G.18](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=25)

### Item 4.6 continuation. Oblong double-sided Type C3 plate

The `timber-toothed-plate` command now generates the Type C3 plate. It is 73 × 130 mm in plan and 28 mm high with 1.5 mm sheet thickness, a Ø26 mm centre hole and two Ø16 mm side holes. Its 28 teeth alternate on both faces. Six short teeth along each long edge project 8 mm and the remaining 16 teeth project 13.25 mm. The outline stations, sharp bends, tooth base widths and side-hole centre offsets are CAD selections. Independent IFC readback verified one connected closed solid, the dimensions, the clear holes and the tooth counts, sheet thickness and arrangement. Regeneration passed the same checks and all 34 prior Type C1 and C2 generation scripts and receipts matched. [Egoin Table 5.8](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=81), [DIN 1052 Figure G.5](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=24), [Table G.18](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=25)

### Item 5 continuation. C3 catalogue verification

The staged catalogue contains 141 proposals, comprising 137 additions and four improvements to existing records. The combined geometry audit covers 141 representatives and 974 variants. All 140 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 141 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is Type C4, a single-sided 73 × 130 mm oblong plate. The section requires eight tall teeth, six short teeth, a raised centre collar and two Ø16 mm side holes. Model its own asymmetric edge pattern from Figure G.6 and generate the four centre bores in Table G.19. [DIN 1052 Figure G.6 and Table G.19](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=26), [E DIN 1052 clause V.4.7](https://www.irbnet.de/daten/rswb/00049018183.pdf#page=199)

### Item 4.6 continuation. Oblong single-sided Type C4 plate

The `timber-toothed-plate` command now generates the Type C4 73 × 130 mm plate with Ø16.4, Ø20.4, Ø22.4 or Ø24.4 mm centre clearance. The single draft representative uses Ø20.4 mm. The 1.5 mm web carries a collar 4 mm high from the underside, two Ø16 mm side holes, eight teeth projecting 13.25 mm and six teeth projecting 8 mm. The generator follows the half-turn edge pattern in Figure G.6. The outline stations, sharp bends, tooth base widths and side-hole centre offsets are CAD selections. All four IFC exports reopened as single closed solids and passed envelope, collar, clear hole, tooth count and projection checks. All 35 earlier Type C1, C2 and C3 generation scripts and receipts matched. [Egoin Table 5.8](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=81), [DIN 1052 Figure G.6 and Table G.19](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=26)

### Item 5 continuation. C4 catalogue verification

The staged catalogue contains 142 proposals, comprising 138 additions and four improvements to existing records. The combined geometry audit covers 142 representatives and 977 variants. All 141 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 142 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the rectangular Type C5 double-sided plate. Table G.20 gives two square sizes, each with a square internal opening, 36 outer teeth and 20 inner teeth. Use Figure G.7 to locate the four corner nail holes and establish the outline and inner opening datums. [DIN 1052 Figure G.7 and Table G.20](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=27)

### Item 4.6 continuation. Square double-sided Type C5 plate

The `timber-toothed-plate` command now generates the Type C5 100 and 130 mm square plates. The single C5 100 draft has a 40 mm square clear opening, 16 mm overall height and 1.35 mm sheet thickness. The 130 mm configuration has a 52 mm square clear opening. Both sizes have four corner nail holes and 36 outer and 20 inner teeth alternating between the two sheet faces. The toothed outline proportions, tooth widths, sharp bend geometry and corner hole dimensions are CAD selections. Independent IFC readback verified both closed solids, the clear opening over the full height, the corner holes and the tooth counts and direction. All 39 earlier C1 through C4 scripts and receipts matched. [Egoin Table 5.9](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=82), [DIN 1052 Figure G.7 and Table G.20](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=27)

### Item 5 continuation. C5 catalogue verification

The staged catalogue contains 143 proposals, comprising 139 additions and four improvements to existing records. The combined geometry audit covers 143 representatives and 978 variants. All 142 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 143 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the round Type C6 toothed plate. The handbook gives four outside diameters, two bore options per diameter and the sheet thickness and height. Check the contemporary drawing for the 24 alternating exterior teeth and two optional nail holes before extending the generator. [Egoin Figure 5.8](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=82), [Table 5.10](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 4.6 continuation. Round double-sided Type C6 toothed plate

The `timber-toothed-plate` command now generates the Type C6 38, 50, 63 and 75 mm plates using both bore endpoints from Table 5.10 and optional nail holes. Intermediate bores remain to be confirmed from EN 912 Table C.6. The C6 50 draft has a Ø12.5 mm clear bore and two nail holes, with 24 exterior teeth alternating on the sheet faces. The toothed root diameter, tooth base widths, sharp bend geometry and nail-hole diameters are CAD selections. Independent IFC readback verified all 16 configurations, including the small plate with its largest bore and both nail holes. All 41 earlier C1 through C5 generation scripts and receipts matched. [Egoin Figure 5.8](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=82), [Table 5.10](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 5 continuation. C6 catalogue verification

The staged catalogue contains 144 proposals, comprising 140 additions and four improvements to existing records. The combined geometry audit covers 144 representatives and 993 variants. All 143 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 144 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The Czech edition of the EN 912:1999 corrigendum agrees with the C1 and C5 table inputs and supports 5.5 mm minimum web thickness for B1 160. It lists a Ø22.5 mm hub for B1 80 where the earlier DIN draft lists Ø25.5 mm. Verify B1 80 against the 2011 edition before approving that size. The corrigendum does not contain Tables A.6, B.4, C.6 or C.7. [ČSN EN 912 corrigendum Tables B.1 and C.1](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=2), [Table C.5](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=3)

The next construction component is Type C7, a round plate with 12 teeth on one face and a raised collar around the bolt hole. Check the collar datum and height, then generate the four outside diameters with the documented bore endpoints and optional nail holes. [Egoin Figure 5.8](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=82), [Table 5.10](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 4.6 continuation. Round single-sided Type C7 toothed plate

The `timber-toothed-plate` command now generates the Type C7 38, 50, 63 and 75 mm plates using both bore endpoints from Table 5.10 and optional nail holes. The C7 50 draft has a Ø12.5 mm clear bore, 12 teeth projecting from one face, and a raised collar. The selected collar height is 2.25 mm from the underside for the 0.9 mm sheet, using 2.5 times sheet thickness estimated from Figure 5.8. The collar height and intermediate bore sizes still require confirmation against EN 912 Table C.7. The root diameter, tooth base widths, sharp bend geometry and nail-hole diameters are CAD selections. Independent IFC readback verified all 16 configurations for closed geometry, bore clearance, collar height, envelope, even tooth spacing and nail holes where selected. All 57 earlier C1 through C6 generation scripts and receipts matched. [Egoin Figure 5.8](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=82), [Table 5.10](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 5 continuation. C7 catalogue verification

The staged catalogue contains 145 proposals, comprising 141 additions and four improvements to existing records. The combined geometry audit covers 145 representatives and 1008 variants. All 144 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 145 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the Type C8 double-sided square plate with eight alternating teeth per edge. Compare the documented parallel and 60° fold-line forms and locate the two optional nail holes against Figure 5.9. [Egoin Table 5.11 and Figure 5.9](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 4.6 continuation. Square double-sided Type C8 toothed plate

The `timber-toothed-plate` command now generates the Type C8 38, 50, 63 and 75 mm plates using both bore endpoints from Table 5.11 and optional nail holes. Intermediate bores remain to be confirmed from EN 912 Table C.8. The C8 50 draft has a Ø12.5 mm clear bore and two nail holes, with 32 teeth alternating between the sheet faces. The default `mixed` layout follows Figure 5.9 with six 60° fold lines and two parallel fold lines per edge. The `parallel` layout uses a square web with uniformly spaced parallel folds as a CAD interpretation of the parallel fold-line option. The fold inset, tooth base widths, sharp bend geometry and nail-hole dimensions are CAD selections. Independent IFC readback verified all 32 cases, including envelope, clear bore, nail holes, closed connected solids and counts and orientations of the tooth folds. All 73 earlier C1 through C7 scripts and receipts matched. [Egoin Figure 5.9 and Table 5.11](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 5 continuation. C8 catalogue verification

The staged catalogue contains 146 proposals, comprising 142 additions and four improvements to existing records. The combined geometry audit covers 146 representatives and 1039 variants. All 145 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 146 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is Type C9. Its square web has a raised collar and 16 teeth with 60° fold lines on one face. Check the different cutout pattern and collar dimensions in Figure 5.9 before generation. [Egoin Figure 5.9 and Table 5.11](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 4.6 continuation. Square single-sided Type C9 toothed plate

The `timber-toothed-plate` command now generates the Type C9 38, 50, 63 and 75 mm plates using both bore endpoints from Table 5.11 and optional nail holes. The C9 50 draft has a Ø12.5 mm clear bore and two nail holes, and its 16 teeth project from one face with four 60° fold lines per edge. The collar is modeled 3 mm high from the plate underside, estimated at 2.5 times sheet thickness from Figure 5.9. The collar height and intermediate bore sizes still require confirmation against EN 912 Table C.9. The fold inset, tooth base widths, sharp bend geometry and nail-hole dimensions are CAD selections. Independent IFC readback verified all 16 cases for connected closed geometry, envelope, collar, clear bore, nail holes and the count and inclination of the tooth folds. All 105 earlier C1 through C8 scripts and receipts matched. [Egoin Figure 5.9 and Table 5.11](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=83)

### Item 5 continuation. C9 catalogue verification

The staged catalogue contains 147 proposals, comprising 143 additions and four improvements to existing records. The combined geometry audit covers 147 representatives and 1054 variants. All 146 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 147 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the malleable cast iron Type C10 double-sided ring plate. The Czech corrigendum gives the five dimension rows, root diameters, spike circle diameters, counts and a special face alignment for Ø65. Cross-check those values with the EN 912:2011 geometry and use the DIN drawing to resolve the taper and tip. [Egoin Figure 5.10 and Table 5.12](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=84), [ČSN EN 912 corrigendum Table C.10](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=3), [DIN 1052 Figure G.8](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=28)

### Item 4.6 continuation. Cast Type C10 double-sided spiked ring

The `timber-toothed-plate` command now generates the Type C10 50, 65, 80, 95 and 115 mm malleable iron ring plates. It supports aligned and half-pitch staggered spike patterns, with alignment required for the Ø65 plate. The C10 80 draft has a Ø49.5 mm ring bore and 18 spikes per face on Ø60 mm and Ø70 mm circles. The geometry uses 7.5° taper, a 120° tip angle and a selected Ø0.7 mm truncated tip. It uses separate round conical spikes. Independent IFC readback verified all nine allowed arrangements, including closed solid, dimensions, spike root diameters, centers, angles and face alignment. The CLI rejects a staggered Ø65 export before writing output. All 121 earlier C1 through C9 generation scripts and receipts matched. [Egoin Figure 5.10 and Table 5.12](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=84), [ČSN EN 912 corrigendum Table C.10](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=3), [DIN 1052 Figures and dimensions](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=28)

### Item 5 continuation. C10 catalogue verification

The staged catalogue contains 148 proposals, comprising 144 additions and four improvements to existing records. The combined geometry audit covers 148 representatives and 1062 variants. All 147 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 148 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

The next construction component is the Type C11 single-sided cast plate. Tabulated spike circles and counts differ from C10. Use the sectional drawing to resolve the bore collar and the Ø80 plate's 26.5° transition before extending the cast spike generator. [ČSN EN 912 corrigendum Table C.11](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=3), [DIN 1052 Table G.22](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=31)

### Item 4.6 continuation. Cast Type C11 single-sided spiked plate

The `timber-toothed-plate` command now generates the Type C11 50, 65, 80, 95 and 115 mm malleable iron plates. The C11 80 draft has a Ø20.5 mm bolt bore and 22 spikes on Ø57 mm and Ø69 mm circles. All sizes have a 3 mm collar rise. The Ø80 transition measures 26.5° from the web plane in the draft and the other sizes use a 4 mm fillet. The generator uses separate round conical spikes and selected Ø0.7 mm truncated tips. Independent IFC readback verified all five solids for dimensions, ring layout and spike counts, spike profiles and collar geometry. All 130 earlier C1 through C10 scripts and receipts matched. [Egoin Figure 5.11 and Table 5.13](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=84), [ČSN EN 912 corrigendum Table C.11](https://seznamcsn.agentura-cas.cz/soubory/opravy/73/59118/Zmeny/61733.pdf#page=3), [DIN 1052 Figure G.9](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=30), [Table G.22](https://www.niedersachsen.de/download/65982/Nds._MBl._Nr._16_2006_-_Anlage_S._467-501.pdf#page=31)

### Item 5 continuation. C11 catalogue verification

The staged catalogue contains 149 proposals, comprising 145 additions and four improvements to existing records. The combined geometry audit covers 149 representatives and 1066 variants. All 148 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 149 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

Before the next component, correct and requalify the two largest Type C1 sizes. DIN Media's EN 912:2011 edition notes specify 2 mm sheet thickness for Ø140 and Ø165. The local C1 dataset currently carries the earlier 1.65 mm and 1.8 mm values. Recheck both nail-hole states and the library audit. The edition notes also confirm that B1 dimensions changed in 2011. The earlier Czech corrigendum is historical evidence for B1 80, so the 2011 hub dimension still requires confirmation. [DIN EN 912:2011 edition notes](https://www.dinmedia.de/en/standard/din-en-912/143104385)

Then model the Type D1 bevelled hardwood connector. Check the major and end-face diameters and central bore against Figure 5.12 and its dimensional table. [Egoin Figure 5.12 and Table 5.15](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=86)

### Item 4.6 continuation. C1 sheet thickness correction

Updated the local Ø140 and Ø165 Type C1 configurations to 2 mm sheet thickness from the DIN EN 912:2011 edition note. The qualified Ø95 representative retains its original IFC hash. Independent IFC readback passed for all 14 size and nail-hole configurations, including the corrected sheet thickness on the four affected exports. The draft companion and intake record now include the DIN reference. [DIN EN 912:2011 edition notes](https://www.dinmedia.de/en/standard/din-en-912/143104385)

### Item 4.6 continuation. Bevelled oak Type D1 block connector

The `timber-block-connector` command now generates both Type D1 sizes in the handbook. The D1 100 draft has a Ø100 mm midplane, Ø95 mm end faces, a 40 mm height and a Ø14 mm clear bore. The generator records clear oak and a grain direction perpendicular to the bore axis. Independent IFC readback verified both closed solids, the maximum and end diameters, height, bevels and clear bores. [Egoin Figure 5.12 and Table 5.15](https://egoin.com/wp-content/uploads/2021/03/Guia-calculo_uniones_estructuras.pdf#page=86)

### Item 5 continuation. D1 catalogue verification

The staged catalogue contains 150 proposals, comprising 146 additions and four improvements to existing records. The combined geometry audit covers 150 representatives and 1067 variants. All 149 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 150 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. Floating aircraft nutplate source review

The next component is the MS21075 low-height two-lug floating nutplate. Review the public revision H drawing for the rivet pitch, mounting-hole options, joint float and assembled envelope. Use one catalogue representative, with cage and captive nut geometry controlled by the drawing and explicit CAD selections. [MS21075 revision H drawing and Table I](https://www.fastenerz.com/specs/ms21075.pdf#page=1)

### Item 4.7 continuation. MS21075 floating aircraft nutplate

The `floating-nutplate` command implements the public MS21075 revision H drawing. Its tracked recipe covers 24 designations across six thread sizes and both eyelet and dry-film lubricant states. The single MS21075L3N catalogue draft has separate cage and captive nut solids, a 0.500 in rivet pitch, a 0.250 in overall height and a smooth 10-32 fit bore. Optional eyelets are exported as two additional solids. The float arguments position the nut within 0.020 in of the cage centre. The cage rails, nut contour and eyelet wall dimensions are CAD selections. Independent IFC readback verified all 24 centred designations and 24 offset cases, including mounting interfaces, relief bore, eyelet height, clearance and assembly envelope. The CLI rejected a 0.021 in offset before writing output. The recipe uses revision H geometry. NASM21075 superseded that drawing. [MS21075 revision H drawing](https://www.fastenerz.com/specs/ms21075.pdf#page=1), [Float and designation rules](https://www.fastenerz.com/specs/ms21075.pdf#page=2), [Checked recipe](data/component-recipes/ms21075h.json)

The next aerospace component is the one-lug floating nutplate under MS21061. Obtain the public drawing and check its asymmetric cage, rivet-hole arrangement and float limits before reusing the captured-nut geometry. [DLA NASM21061 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206393)

### Item 5 continuation. MS21075 catalogue verification

The staged catalogue contains 151 proposals, comprising 147 additions and four improvements to existing records. The combined geometry audit covers 151 representatives and 1114 variants. All 150 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 151 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. MS21061 one-lug floating aircraft nutplate

The `floating-nutplate` command now supports public MS21061 revision G. Its tracked recipe covers 28 designations across eight thread sizes, two lubricant options and the plain or dimpled mounting forms listed in Table I. The single MS21061L3K draft has a separate cage and captive nut. Both rivet holes sit on one lug, spaced 0.312 in apart, with the nearer hole 0.344 in from the nut axis. The K form uses the 100° dimpled profile. The model uses a smooth bore, CAD-selected cage and nut contours, and allows radial nut offsets up to 0.030 in. Independent IFC readback verified all 28 centred and 28 offset cases, including mounting positions, dimple angle, clearances and envelope. The CLI rejected a 0.031 in offset before generating output. All 72 tested MS21075 scripts and receipts matched the earlier revision. [MS21061G drawing and requirements](https://everyspec.com/MS-Specs/MS2/MS21000-MS21999/MS21061G_10114/), [NASM21061 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206393), [Checked recipe](data/component-recipes/ms21061g.json)

The next aerospace component is the MS21055 corner nutplate. Review the revision G drawing for the two mounting-hole offsets, boss, allowable plate envelope and plain or dimpled mounting forms. [DLA NASM21055 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=207435)

### Item 5 continuation. MS21061 catalogue verification

The staged catalogue contains 152 proposals, comprising 148 additions and four improvements to existing records. The combined geometry audit covers 152 representatives and 1169 variants. All 151 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 152 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. MS21055 fixed corner aircraft nutplate

The `nutplate` command now generates all 32 designations in MS21055 revision G Table I. The ten thread sizes range from 0.112-40 UNJC-3B to 0.625-18 UNJF-3B. The single MS21055L3K catalogue draft has two perpendicular rivet offsets of 0.344 in and a 10-32 fit bore with the drawing's 0.194 in diameter by 0.062 in deep mounting-side counterbore. The K option uses a 100° countersink. Plate contour and smooth fit bore are CAD selections. Independent IFC readback verified all designations for closed solids, mounting-hole positions and profiles, bore and counterbore, and envelope. [MS21055 revision G drawing](https://everyspec.com/MS-Specs/MS2/MS21000-MS21999/MS21055G_15021/), [NASM21055 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=207435), [Checked recipe](data/component-recipes/ms21055g.json)

### Item 5 continuation. MS21055 catalogue verification

The staged catalogue contains 153 proposals, comprising 149 additions and four improvements to existing records. The combined geometry audit covers 153 representatives and 1200 additional variants. All 152 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 153 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. MS21069 reduced rivet spacing

The next component is the MS21069 two-lug low-height fixed nutplate. Review revision G for rivet pitch, the K mounting option, counterbore rules and the extent of the size table. [MS21069 drawing archive](https://www.abbottaerospace.com/downloads/ms21069-nut-self-locking-plate-two-lug-reduced-rivet-spacing-low-height-steel-125-ksi-ftu-450-f/)

The `nutplate` command now supports 30 MS21069 revision G designations across nine thread sizes. The MS21069L3K representative has 0.500 in rivet pitch with two 100° mounting countersinks. The size 04 K form uses a 0.192 in entry diameter within the specified tolerance. The model uses a smooth thread bore and CAD-selected plate and boss contours. Independent IFC readback verified all 30 designations for closed solids, mounting-hole positions and profiles, head envelope and thread relief. The shared fixed-nutplate generator also adds the required mounting-side thread-entry countersink to the eight MS21055 designations in sizes 04 and 06. All 32 MS21055 designations passed requalification. [MS21069 revision G drawing](https://everyspec.com/MS-Specs/MS2/MS21000-MS21999/MS21069G_15028/), [MS21055 revision G drawing](https://everyspec.com/MS-Specs/MS2/MS21000-MS21999/MS21055G_15021/), [Checked MS21069 recipe](data/component-recipes/ms21069g.json)

### Item 5 continuation. MS21069 catalogue verification

The staged catalogue contains 154 proposals, comprising 150 additions and four improvements to existing records. The combined geometry audit covers 154 representatives and 1229 additional variants. All 153 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 154 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. MS51830 key-locked threaded insert

Review the active MS51830 revision G drawing for miniature and lightweight insert bodies, key quantities, thread combinations and dimensional limits. Prepare one representative and a generator for the verified designations. [DLA MS51830 document history](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=43404)

The `key-locked-insert` command now generates all 192 combinations of the 16 MS51830G thread pairs, four material designators and three internal-lock states. The single MS51830CA106L draft has a 0.375 in long A286 body and two separate 302 stainless steel keys, with 0.190 in projection in their initial position. The generator provides smooth thread envelopes, CAD-selected key shanks and slots, and simplified external relief for the internal-lock option. Independent IFC readback verified closed solids, body envelope, bore and entrance, key count, spacing, projection and section dimensions. The CLI rejected an unsupported dash number before export. [DLA MS51830 revision G](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=43404), [Checked recipe](data/component-recipes/ms51830g.json)

### Item 5 continuation. MS51830 catalogue verification

The staged catalogue contains 155 proposals, comprising 151 additions and four improvements to existing records. The combined geometry audit covers 155 representatives and 1420 additional variants. All 154 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 155 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. MS51831 heavy-duty key-locked threaded insert

Use the active MS51831 revision H drawing to generate the heavy-duty body and keys. Verify the longer locked bodies in the three largest diameters in both thread series. [DLA MS51831 document history](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=43405)

The `key-locked-insert` command now generates all 264 MS51831H designations across 22 thread pairs. The MS51831CA209L representative has four separate keys projecting 0.250 in above the 1.250 in long A286 body. Both lock suffixes use the extended length tabulated for the three largest diameters. Thread surfaces are smooth fit envelopes. Key shanks, slots and lock relief are simplified. Independent IFC readback verified closed solids, diameters, bore profile, body lengths, key positions and locking relief. All 192 MS51830 script and receipt pairs matched the earlier version. [DLA MS51831 revision H](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=43405), [Checked recipe](data/component-recipes/ms51831h.json)

### Item 5 continuation. MS51831 catalogue verification

The staged catalogue contains 156 proposals, comprising 152 additions and four improvements to existing records. The combined geometry audit covers 156 representatives and 1683 additional variants. All 155 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 156 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. MS51832 extra-heavy-duty key-locked threaded insert

Use the MS51832 revision E tables for external thread diameters, key dimensions and locked body lengths. Verify the change to four keys at 0.250 in internal thread diameter. [DLA MS51832 document history](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=43406)

The `key-locked-insert` command now generates all 264 MS51832E designations across 22 thread pairs. The MS51832CA102L representative has a nominal 0.500 in external thread diameter and four keys around a 0.250-20 internal thread. The generator follows revision E's two-key rule for the 0.190 in sizes, the locked body length changes and the tabulated differences in minor diameter. Thread surfaces are smooth fit envelopes. Key shanks, slots and lock relief are simplified. Independent IFC readback verified all designations for closed solids, body envelope, bore and entrance, key count and placement, and lock relief. The 456 earlier MS51830 and MS51831 script and receipt pairs matched. [DLA MS51832 revision E](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=43406), [Checked recipe](data/component-recipes/ms51832e.json)

### Item 5 continuation. MS51832 catalogue verification

The staged catalogue contains 157 proposals, comprising 153 additions and four improvements to existing records. The combined geometry audit covers 157 representatives and 1946 additional variants. All 156 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 157 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. MS21208 free-running helical threaded insert

Use the public MS21208 revision B drawing to check coarse and fine thread designations, coil count, free outer diameter and wire section. Record the drawing's inactive-for-design status and its successor series separately from the legacy geometry. Use one catalogue representative. [DLA MS21208 document history](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=39948)

The `helical-insert` command now generates the first 39 qualified legacy MS21208B designations across 13 thread sizes, with 1, 1.5 and 2 nominal-diameter length options for each. The single MS21208C4-15 draft has a 1/4-20 thread designation, a 0.375 in nominal installation length and 5.75 counted free coils. The sweep has a simplified six-sided wire profile and an integral drive tang. The free pitch and tang contour are CAD selections. The break-off notch is omitted. Independent IFC readback verified a single closed wire, free coil count, CAD pitch, wire section, coil diameter and tang extent for all qualified designations. Sheet 1 identifies MS122076 through MS122275 and MS124651 through MS124850 as successor families for design. Finish transcribing the larger coil rows and verify the alternative coil-count datum above 0.625-11. [DLA MS21208 revision B](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=39948), [Checked recipe](data/component-recipes/ms21208b.json)

### Item 5 continuation. MS21208 catalogue verification

The staged catalogue contains 158 proposals, comprising 154 additions and four improvements to existing records. The combined geometry audit covers 158 representatives and 1984 additional variants. All 157 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 158 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. Complete MS21208 size table

The MS21208B recipe now covers all 99 designations across 18 coarse and 15 fine thread sizes. The generator uses the drawing's 180° coil-count datum for coarse sizes 0.750-10 and larger. Smaller coarse sizes and all fine sizes use 90°. The expanded review also corrected F9-20 to 17⅛ free coils. Independent IFC readback passed for all designations. The same catalogue representative retains its verified IFC hash. The combined audit now covers 158 representatives and 2044 additional variants. [DLA MS21208 revision B](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=39948)

### Item 4.7 continuation. MS21209 screw-locking helical threaded insert

Use the public MS21209 revision E drawing to check grip-coil placement, flat count, installed thread series and free insert dimensions. Track NASM21209 as its successor. [DLA MS21209 document history](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=39949)

The `helical-insert` command now generates the first 105 qualified MS21209E designations across seven thread sizes, five nominal-length factors and three finish choices. The MS21209F6-20L representative has a 3/8-24 thread designation, a 0.750 in nominal installation length and a two-coil grip zone with six sides. The grip depth, transition, wire section, tang bend and free pitch use simplified CAD geometry. The break-off notch is omitted. Independent IFC readback verified closed geometry, coil count and diameter, grip-zone position and radial depth, and tang extent for all qualified designations. All 99 MS21208 scripts and receipts matched. Continue with the remaining MS21209E thread sizes and their five length rows. [DLA MS21209 revision E](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=39949), [NASM21209 adoption](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=203448), [Checked recipe](data/component-recipes/ms21209e.json)

### Item 5 continuation. MS21209 catalogue verification

The staged catalogue contains 159 proposals, comprising 155 additions and four improvements to existing records. The combined geometry audit covers 159 representatives and 2148 additional variants. All 158 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 159 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.7 continuation. Complete MS21209 size table

The MS21209E recipe now covers 205 size and length pairs across 22 coarse and 19 fine thread sizes. The three finish selections yield 615 listed designations. Independent IFC readback passed for the 170 added geometries. All finish selections generated identical geometry for each size and length, with distinct finish metadata. Four long sizes use selected free diameters below the tolerance midpoint to account for sweep miters. The grip zone follows the drawing's primary flat-count configuration. The same catalogue representative retains its verified IFC hash. The combined audit now covers 159 representatives and 2318 additional variants. [DLA MS21209 revision E](https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=39949)

### Item 4.3 continuation. Hardened parallel dowel pin with extraction thread

Implement both insertion-end forms in ISO 8735:1997 and the commercial length schedule. Verify the cylindrical envelope, crown or flat end, blind extraction hole and its entry profile. The English and French previews differ on the Ø10 insertion lead and thread depth. Use English dimensional values and check those two values against the FIBRO engineering table. [ISO 8735:1997](https://www.iso.org/standard/21794.html), [FIBRO dimensional drawing](https://static.shop.fibro.com/assets/EN/document/doc_2361_1_english.pdf)

The `tapped-dowel-pin` command implements both ISO 8735:1997 forms across ten diameters. It accepts all 308 commercial form, diameter and length pairs and the drawing's 20 mm length steps above 200 mm. The single Type A Ø10 × 40 mm catalogue representative has a 10 mm crown radius, a 3 mm insertion lead and an M6 × 1 extraction bore with a 10 mm thread depth. Those Ø10 dimensions follow the English preview and match the FIBRO technical table. The interior has smooth thread and drill envelopes with a CAD-selected drill point. The optional vent flat or groove is omitted. Independent IFC readback verified all commercial pairs and 20 additional 220 mm cases, including end form, shank and bore dimensions. The CLI rejected a 210 mm length before export. All six earlier ISO 8734 script and receipt pairs matched. [ISO 8735:1997](https://www.iso.org/standard/21794.html), [English axial dimensions](https://cdn.standards.iteh.ai/samples/21794/5336932a636449df82213642fd4cdca8/ISO-8735-1997.pdf#page=5), [Commercial length schedule](https://cdn.standards.iteh.ai/samples/21794/c05b20bcac5d473392b455774fb06cc3/ISO-8735-1997.pdf#page=5), [FIBRO table](https://static.shop.fibro.com/assets/EN/document/doc_2361_1_english.pdf)

### Item 5 continuation. ISO 8735 catalogue verification

The staged catalogue contains 160 proposals, comprising 156 additions and four improvements to existing records. The combined geometry audit covers 160 representatives and 2645 additional variants. All 159 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 160 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Unhardened taper pin with extraction thread

Implement the 1:50 taper, extraction hole, ground and turned finish options and commercial size lengths from ISO 8736:1986. Verify the cone at both bearing shoulders and the blind hole profile. [ISO 8736:1986](https://www.iso.org/standard/16145.html), [EN 28736 adoption preview](https://cdn.standards.iteh.ai/samples/8267/73905bb66b324bc5bbe924e0cfd9788c/SIST-EN-28736-1996.pdf#page=8)

The `tapped-taper-pin` command now generates all 308 commercial ISO 8736 form, diameter and length pairs and accepts lengths above 200 mm in 20 mm steps. The Type B Ø12 × 60 mm draft has a 1:50 taper and an M8 × 1.25 blind extraction hole at its large end. The thread and drill use smooth diameter envelopes, with a CAD-selected drill point. Independent IFC readback verified all 154 distinct commercial geometries and ten 220 mm cases. Each Type A ground and Type B turned pair generates the same geometry with different surface roughness metadata. The 328 ISO 8735 scripts and receipts matched. [ISO 8736:1986](https://www.iso.org/standard/16145.html), [EN 28736 adoption table](https://cdn.standards.iteh.ai/samples/8267/73905bb66b324bc5bbe924e0cfd9788c/SIST-EN-28736-1996.pdf#page=8)

### Item 5 continuation. ISO 8736 catalogue verification

The staged catalogue contains 161 proposals, comprising 157 additions and four improvements to existing records. The combined geometry audit covers 161 representatives and 2808 additional variants. All 160 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 161 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Unhardened taper pin with external thread

Use the ISO 8737:1986 figure and table to model nominal pin length including the external thread and dog point. Verify the 1:50 taper, the thread projection and the stated commercial length ranges. [ISO 8737:1986](https://www.iso.org/standard/16146.html), [Dimensioned pin drawing](https://cdn.standards.iteh.ai/samples/16146/a40c902787b646f880cc8eabac7b458c/ISO-8737-1986.pdf#page=4)

The `external-thread-taper-pin` command now generates all 47 commercial diameter and length pairs from ISO 8737:1986. It accepts lengths above 400 mm in 40 mm increments and rejected 420 mm before export. The single Ø12 × 100 mm representative has a 1:50 body taper and a crowned dog point beyond its smooth M12 × 1.75 thread envelope. The small-end radius, thread transition and values selected within the table ranges are CAD choices. Independent IFC readback verified all 47 commercial forms and one 440 mm case for each of the 11 diameters. It checked the overall envelope, 1:50 taper, projection and dog point. [ISO 8737:1986](https://www.iso.org/standard/16146.html), [Dimensioned pin drawing](https://cdn.standards.iteh.ai/samples/16146/a40c902787b646f880cc8eabac7b458c/ISO-8737-1986.pdf#page=4)

### Item 5 continuation. ISO 8737 catalogue verification

The staged catalogue contains 162 proposals, comprising 158 additions and four improvements to existing records. The combined geometry audit covers 162 representatives and 2865 additional variants. All 161 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 162 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.2 continuation. Plain washer for the cotter end of a clevis pin

Implement ISO 8738:1986 using the grade A dimension table. Verify bore, outside diameter and thickness across the nominal pin diameters. [ISO 8738:1986](https://www.iso.org/standard/16147.html), [EN 28738 adoption table](https://cdn.standards.iteh.ai/samples/8283/83c657416faf4fd091e7e323d3bc9f9a/SIST-EN-28738-1996.pdf#page=8)

The `plain-washer` command now generates all 26 grade A clevis pin washer sizes from Ø3 to Ø100 mm. The single size 8 representative has a selected Ø8.11 mm midpoint bore, Ø15 mm outside diameter, 2 mm nominal thickness and 160 HV steel metadata. Independent IFC readback verified all sizes for a single closed annulus with the specified radii and thickness. It also checked that the faceted hole clears the nominal pin. [ISO 8738:1986](https://www.iso.org/standard/16147.html), [EN 28738 adoption table](https://cdn.standards.iteh.ai/samples/8283/83c657416faf4fd091e7e323d3bc9f9a/SIST-EN-28738-1996.pdf#page=8), [Material and designation](https://cdn.standards.iteh.ai/samples/16147/1c86a5baa3914d7988a0adcdb5844462/ISO-8738-1986.pdf#page=5)

### Item 5 continuation. ISO 8738 catalogue verification

The staged catalogue contains 163 proposals, comprising 159 additions and four improvements to existing records. The combined geometry audit covers 163 representatives and 2890 additional variants. All 162 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 163 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Headless clevis pin

Use the ISO 2340:1986 figures and table for the headless body, edge form, cotter-hole locations and commercial lengths for Type A and Type B. [ISO 2340:1986](https://www.iso.org/standard/7176.html), [Dimensioned pin drawing](https://cdn.standards.iteh.ai/samples/7176/c3ebe614cd5a4adc9bbe1e93c5e5054e/ISO-2340-1986.pdf#page=4)

The `headless-clevis-pin` command now generates all 650 commercial form, diameter and length pairs from ISO 2340:1986, plus lengths above 200 mm in 20 mm increments. The single Type B Ø20 × 100 mm representative has two Ø5 mm cotter holes at 8 mm from their respective ends and 30° end chamfers. The command accepts Type B hole diameter and symmetric hole-spacing overrides. The CAD uses nominal diameters and the maximum end chamfer, with the local hole-edge deburring omitted. Independent IFC readback verified all form and diameter length limits, 220 mm cases and alternate hole configurations for all 26 Type B diameters. All 650 standard pairs were checked through the script generator. [ISO 2340:1986](https://www.iso.org/standard/7176.html), [Dimensioned pin drawing](https://cdn.standards.iteh.ai/samples/7176/c3ebe614cd5a4adc9bbe1e93c5e5054e/ISO-2340-1986.pdf#page=4), [Commercial length schedule](https://cdn.standards.iteh.ai/samples/7176/c3ebe614cd5a4adc9bbe1e93c5e5054e/ISO-2340-1986.pdf#page=5)

### Item 5 continuation. ISO 2340 catalogue verification

The staged catalogue contains 164 proposals, comprising 160 additions and four improvements to existing records. The combined geometry audit covers 164 representatives and 3070 additional variants. All 163 prior representative IFC hashes matched. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 164 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Expand the headed clevis pin recipe

Check the ISO 2341:1986 tables for Type A and Type B headed clevis pins. Extend the existing generator and connect the existing representatives to the verified recipe. [ISO 2341:1986](https://www.iso.org/standard/7178.html), [Dimension and length table](https://cdn.standards.iteh.ai/samples/7178/68cd81aa0ed540df857a46598d6b460a/ISO-2341-1986.pdf#page=5)

The `clevis-pin` command now generates all 650 commercial ISO 2341 form, diameter and length pairs and accepts lengths above 200 mm in 20 mm increments. The two existing Ø8 × 40 mm drafts now use the tracked recipe and include the 45° head edge chamfer and 0.6 mm under-head radius. Type B accepts a hole diameter and an axis distance from the head bearing face, subject to the minimum end distance. The generator retains the previous geometry for legacy datasets. Independent IFC readback verified both updated drafts, the commercial length extremes, 220 mm lengths and alternate hole configurations for all 26 Type B diameters. All 650 standard pairs were checked through the script generator. [ISO 2341:1986](https://www.iso.org/standard/7178.html), [Dimension and length table](https://cdn.standards.iteh.ai/samples/7178/68cd81aa0ed540df857a46598d6b460a/ISO-2341-1986.pdf#page=5)

### Item 5 continuation. ISO 2341 catalogue verification

The staged catalogue contains 164 proposals. Both ISO 2341 draft records retain their identifiers and have updated IFCs and regeneration companions. All other 162 representative IFC hashes matched. The combined geometry audit covers 164 representatives and 3250 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 164 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Expand the split pin recipe

Review the ISO 1234:1997 shank, eye and unequal leg dimensions and the commercial length chart. Extend the existing generation command and catalogue representative across the verified size range. [ISO 1234:1997](https://www.iso.org/standard/20000.html), [Dimensions](https://cdn.standards.iteh.ai/samples/20000/20c8379e049642bc9694ccddf451fad5/ISO-1234-1997.pdf#page=4), [Commercial length schedule](https://cdn.standards.iteh.ai/samples/20000/20c8379e049642bc9694ccddf451fad5/ISO-1234-1997.pdf#page=5)

The `split-pin` command now generates all 175 commercial diameter and length pairs from ISO 1234:1997. The existing Ø2 × 20 mm draft uses one continuous half-round sweep with a 3.40 mm eye and 2 mm leg extension. The model uses selected wire and eye dimensions within the tabulated limits, a CAD-selected unformed gap and smooth shoulder, and square ends permitted by Figure 1. Independent IFC readback verified all 175 models for closed geometry, half-round legs, eye width and setback, and the unequal leg lengths. Legacy inputs passed a script and receipt comparison. [ISO 1234:1997](https://www.iso.org/standard/20000.html), [Drawing](https://cdn.standards.iteh.ai/samples/20000/20c8379e049642bc9694ccddf451fad5/ISO-1234-1997.pdf#page=3), [Dimensions](https://cdn.standards.iteh.ai/samples/20000/20c8379e049642bc9694ccddf451fad5/ISO-1234-1997.pdf#page=4), [Commercial length schedule](https://cdn.standards.iteh.ai/samples/20000/20c8379e049642bc9694ccddf451fad5/ISO-1234-1997.pdf#page=5)

### Item 5 continuation. ISO 1234 catalogue verification

The staged catalogue contains 164 proposals. The updated ISO 1234 draft retains its identifier. All other 163 representative IFC hashes matched. The combined geometry audit covers 164 representatives and 3424 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 164 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Unhardened parallel pin

Model ISO 2338:1997 unhardened parallel pins in the main chamfered-end form. Use the commercial length schedule and expose both standard tolerance classes and materials as parameters. [ISO 2338:1997](https://www.iso.org/standard/20001.html), [Pin drawing](https://cdn.standards.iteh.ai/samples/20001/5b26cece48c448b782c0de1eccb5b16c/ISO-2338-1997.pdf#page=3), [Length schedule](https://cdn.standards.iteh.ai/samples/20001/5b26cece48c448b782c0de1eccb5b16c/ISO-2338-1997.pdf#page=4)

The `unhardened-parallel-pin` command generates 259 commercial pairs across 20 diameters from Ø0.6 to Ø50 mm, with 20 mm length steps above 200 mm. Select `--fit m6` or `h8` and `--material St` or `A1`. The two material and fit selections change the designation, hardness and roughness metadata. The CAD uses nominal diameters and the drawing's flat 15° chamfered ends. Independent IFC readback verified all 259 commercial geometries and one 220 mm model per diameter, including shank radius, length and the four end and chamfer planes. All four material and fit combinations were checked at every tested size and length through the script generator. The catalogue has one Ø12 × 40 mm representative in m6 unhardened steel. [Material and fit requirements](https://cdn.standards.iteh.ai/samples/20001/5b26cece48c448b782c0de1eccb5b16c/ISO-2338-1997.pdf#page=5)

### Item 5 continuation. ISO 2338 catalogue verification

The staged catalogue contains 165 proposals, comprising 161 additions and four improvements to existing records. All other 164 representative IFC hashes matched. The combined geometry audit covers 165 representatives and 3702 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 165 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Expand hardened parallel dowel pins

Check the ISO 8734:1997 standard drawing, commercial length chart and designation examples. Extend the existing pin command to all 13 diameters, the two steel hardening treatments and C1 stainless steel. Use the existing nominal chamfered geometry and update the Ø6 × 30 mm representative's regeneration companion. [ISO 8734:1997](https://www.iso.org/standard/20002.html), [Drawing](https://cdn.standards.iteh.ai/samples/20002/ba95529de6a64437ac7454e14dbd2ef6/ISO-8734-1997.pdf#page=3), [Complete French length chart](https://cdn.standards.iteh.ai/samples/20002/14a8882fe4004ddda787ba05feab8cfc/ISO-8734-1997.pdf#page=4), [Material requirements](https://cdn.standards.iteh.ai/samples/20002/ba95529de6a64437ac7454e14dbd2ef6/ISO-8734-1997.pdf#page=5)

The `parallel-dowel-pin` command now generates all 170 commercial diameter and length pairs from Ø1 to Ø20 mm, plus 20 mm steps above 100 mm. Select `--material-form A` for through-hardened steel, `B` for case-hardened steel or `C1` for martensitic stainless steel. The CAD uses the nominal m6 shaft diameter and flat 15° chamfered ends. Independent IFC readback verified all 170 commercial geometries and one 120 mm model per diameter. The three material selections were checked for matching geometry and distinct designation and material properties. The existing Type A Ø6 × 30 mm draft regenerates the same mesh and keeps its IFC and preview bytes. The six previous dimension-file cases reproduced their scripts and receipts. [Designation examples](https://cdn.standards.iteh.ai/samples/20002/ba95529de6a64437ac7454e14dbd2ef6/ISO-8734-1997.pdf#page=6)

### Item 5 continuation. ISO 8734 catalogue verification

The staged catalogue contains 165 proposals. All 165 representative IFC hashes matched. The combined geometry audit covers 165 representatives and 3884 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 165 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Unhardened parallel pin with extraction thread

Use the ISO 8733:1997 drawing, dimension table and material requirements to model the parallel shank, chamfers and blind extraction bore. Verify the complete length table against the French preview and expose the St and A1 material choices. [ISO 8733:1997](https://www.iso.org/standard/21793.html), [Drawing](https://cdn.standards.iteh.ai/samples/21793/f25d45354b364e29ad71bdd169e1bf03/ISO-8733-1997.pdf#page=3), [Complete French dimension chart](https://cdn.standards.iteh.ai/samples/21793/bac99f3c923f4d67828b8d433ff7f15b/ISO-8733-1997.pdf#page=5)

The `unhardened-tapped-dowel-pin` command now generates all 154 commercial diameter and length pairs from Ø6 to Ø50 mm and supports longer lengths in 20 mm increments above 200 mm. The single Ø25 × 80 mm draft uses the M16 × 2-6H extraction designation, a 24 mm thread depth and 35 mm drill depth. Select `--material St` or `A1`. The two options share nominal geometry and have separate designation and hardness metadata. The bore uses smooth thread and drill envelopes with a CAD-selected drill point. The optional ventilation flat or groove is omitted. Independent IFC readback verified all 154 commercial geometries and one 220 mm model per diameter. The two material selections were checked for every pair. The existing ISO 8735 and ISO 8736 recipes retained their scripts and receipts. [ISO 8733 material and designation](https://cdn.standards.iteh.ai/samples/21793/f25d45354b364e29ad71bdd169e1bf03/ISO-8733-1997.pdf#page=5)

### Item 5 continuation. ISO 8733 catalogue verification

The staged catalogue contains 166 proposals, comprising 162 additions and four improvements to existing records. All other 165 representative IFC hashes matched. The combined geometry audit covers 166 representatives and 4047 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 166 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Expand unhardened taper pins

Extend the ISO 2339:1986 recipe across its commercial size and length table. Expose ground and turned forms, confirm the 1:50 cone and spherical end allowances, and relink the existing representative to the tracked recipe. [ISO 2339:1986](https://www.iso.org/standard/7174.html), [Dimensioned drawing and commercial length chart](https://cdn.standards.iteh.ai/samples/7174/6d3e6dec32224d188b9d378f45e19cf7/ISO-2339-1986.pdf#page=4), [Material and designation](https://cdn.standards.iteh.ai/samples/7174/6d3e6dec32224d188b9d378f45e19cf7/ISO-2339-1986.pdf#page=5)

The `taper-pin` command now generates all 279 commercial diameter and length pairs from Ø0.6 to Ø50 mm, plus 20 mm steps above 200 mm. Select `--pin-type A` for the ground surface finish or `B` for the turned finish. The CAD retains the nominal h10 datum and 1:50 cone. Its spherical crown radii are derived from the cone shoulders and the tabulated axial allowances. Independent IFC readback verified all 279 commercial geometries and one 220 mm model per diameter. The two finish selections were checked for matching geometry and different roughness and designations. The existing Type A Ø6 × 30 mm draft regenerates the same mesh and keeps its IFC and preview bytes. The two prior diameter datasets reproduced their scripts and receipts. [ISO 2339:1986](https://www.iso.org/standard/7174.html)

### Item 5 continuation. ISO 2339 catalogue verification

The staged catalogue contains 166 proposals. All 166 representative IFC hashes matched. The combined geometry audit covers 166 representatives and 4345 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 166 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Light-duty slotted spring pin

Implement the ISO 13337:2009 free-state spring pin using the two-page length and diameter schedule. Verify the cylindrical wall, longitudinal opening and permitted chamfer configurations. Expose the standard material selections and document the selected standard-form slot and end diameters. Type N requires supplier-defined non-interlocking slot geometry. [ISO 13337:2009](https://www.iso.org/standard/40657.html), [Drawing](https://cdn.standards.iteh.ai/samples/40657/09695f3a99274f66a7f655401b111f09/ISO-13337-2009.pdf#page=5), [First half of dimension chart](https://cdn.standards.iteh.ai/samples/40657/09695f3a99274f66a7f655401b111f09/ISO-13337-2009.pdf#page=6), [Second half of dimension chart](https://cdn.standards.iteh.ai/samples/40657/09695f3a99274f66a7f655401b111f09/ISO-13337-2009.pdf#page=7)

The `light-slotted-spring-pin` command now generates all 614 commercial diameter and length pairs from Ø2 to Ø50 mm, plus 20 mm steps above 200 mm. It supports the St, A and C material designations and the single-chamfer option at nominal diameters of 10 mm and above. The only representative is Ø6 × 30 mm in spring steel with two chamfers. The CAD uses the lower free diameter limit and nominal wall. The lead-in diameter and ordinary slot width are selected for the model. The illustrated free geometry and idealized slot-closure check do not simulate installation or qualify mechanical performance. The supplier-defined Type N slot is outside this recipe. Independent IFC readback verified 117 additional parts at the length limits, at 220 mm and with the permitted single chamfer. The script generator checked all commercial pairs and their allowed chamfer and material selections. The existing ISO 8752 scripts and receipts matched. [Material and slot requirements](https://cdn.standards.iteh.ai/samples/40657/09695f3a99274f66a7f655401b111f09/ISO-13337-2009.pdf#page=8)

### Item 5 continuation. ISO 13337 catalogue verification

The staged catalogue contains 167 proposals, comprising 163 additions and four improvements to existing records. All other 166 representative IFC hashes matched. The combined geometry audit covers 167 representatives and 4462 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 167 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Expand heavy-duty slotted spring pins

Apply the qualified free-state slotted-pin geometry to the ISO 8752:2009 heavy-duty sizes. Verify both pages of the commercial length schedule and preserve the existing representative's draft identifier while updating its slot geometry and regeneration command. [ISO 8752:2009](https://www.iso.org/standard/40658.html), [Drawing](https://cdn.standards.iteh.ai/samples/40658/df4caae79e6b4325b3bc70097ffa4274/ISO-8752-2009.pdf#page=5), [First half of dimension chart](https://cdn.standards.iteh.ai/samples/40658/df4caae79e6b4325b3bc70097ffa4274/ISO-8752-2009.pdf#page=6), [Second half of dimension chart](https://cdn.standards.iteh.ai/samples/40658/df4caae79e6b4325b3bc70097ffa4274/ISO-8752-2009.pdf#page=7)

The `slotted-spring-pin` command now generates all 688 commercial diameter and length pairs from Ø1 to Ø50 mm, plus 20 mm steps above 200 mm. It supports the St, A and C material designations and the one-chamfer option at nominal diameters of 10 mm and above. The existing Ø6 × 30 mm draft keeps its identifier and now uses a 1.857 mm ordinary slot width selected for the free-state CAD. The model uses the lower free diameter limit and nominal wall. The lead-in diameter is a CAD choice. Type N requires the supplier-defined slot. Independent IFC readback verified 135 additional cases at the commercial length limits, 220 mm and the permitted one-chamfer variants. An idealized neutral-arc check verified clearance in the smallest nominal bore without simulating material or installation. All commercial pairs and their allowed chamfer and material selections passed the script generator. The existing legacy ISO 8752 and ISO 13337 scripts and receipts matched. [Material and slot requirements](https://cdn.standards.iteh.ai/samples/40658/df4caae79e6b4325b3bc70097ffa4274/ISO-8752-2009.pdf#page=8)

### Item 5 continuation. ISO 8752 catalogue verification

The staged catalogue contains 167 proposals. All other 166 representative IFC hashes matched. The combined geometry audit covers 167 representatives and 4597 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 167 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Heavy-duty coiled spring pins

Implement the ISO 8748:2007 dimensional series and materials. Verify the free-state strip and both lead-ins against the drawing and table. Derive a parametric spiral with documented clearance and qualify one catalogue representative. [ISO 8748:2007](https://www.iso.org/standard/40661.html), [Drawing](https://cdn.standards.iteh.ai/samples/40661/b01a07652933482cb0b9aa065c86c9f8/ISO-8748-2007.pdf#page=5), [Commercial length and section chart](https://cdn.standards.iteh.ai/samples/40661/b01a07652933482cb0b9aa065c86c9f8/ISO-8748-2007.pdf#page=6)

The `coiled-spring-pin` command now generates all 268 ISO 8748:2007 commercial diameter and length pairs from Ø1.5 to Ø20 mm, plus 20 mm steps above 200 mm. The three material selections set the designation and tabulated double-shear metadata. The single Ø8 × 40 mm spring steel draft uses a Ø8.25 mm free outside diameter, 0.90 mm strip, and Ø7.80 mm end limit. The model uses a selected 2.25-turn spiral and radial clearance. Its trimmed lead-ins approximate the swaged shape. Independent IFC readback verified all 268 commercial geometries and one 220 mm model per diameter for a closed mesh, spiral thickness and clearance, outside diameter and lead-in dimensions. The legacy ISO 8750 geometry and receipt matched. [Material and fit requirements](https://cdn.standards.iteh.ai/samples/40661/b01a07652933482cb0b9aa065c86c9f8/ISO-8748-2007.pdf#page=7)

### Item 5 continuation. ISO 8748 catalogue verification

The staged catalogue contains 168 proposals, comprising 164 additions and four improvements to existing records. All other 167 representative IFC hashes matched. The combined geometry audit covers 168 representatives and 4878 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 168 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Light-duty coiled spring pins

Implement the ISO 8751:2007 light-duty diameter and length series, including its 20 mm steps above 120 mm. Check the thinner strip, free diameter and both end diameters using one catalogue representative. [ISO 8751:2007](https://www.iso.org/standard/40659.html), [Drawing](https://cdn.standards.iteh.ai/samples/40659/f71ffdcecec94159aae8ecec8ec5406b/ISO-8751-2007.pdf#page=5), [Commercial length and section chart](https://cdn.standards.iteh.ai/samples/40659/f71ffdcecec94159aae8ecec8ec5406b/ISO-8751-2007.pdf#page=6)

The `coiled-spring-pin` command now generates all 165 ISO 8751:2007 commercial diameter and length pairs from Ø1.5 to Ø8 mm, plus 20 mm steps above 120 mm. The three material selections set the designation and tabulated double-shear metadata. The single Ø5 × 26 mm spring steel draft uses a Ø5.20 mm free outside diameter, 0.28 mm strip and Ø4.85 mm end limit. Its selected 2.25-turn spiral and radial clearance are CAD dimensions. Trimmed lead-ins approximate the swaged shape. Independent IFC readback verified all 165 commercial geometries and one 140 mm model per diameter for a closed mesh, spiral thickness and clearance, outside diameter and lead-in dimensions. The audit measured coil wall and clearance at mid-length using mesh intersections. The command rejected 130 mm lengths. [ISO 8751:2007](https://www.iso.org/standard/40659.html)

### Item 5 continuation. ISO 8751 catalogue verification

The staged catalogue contains 169 proposals, comprising 165 additions and four improvements to existing records. All other 168 representative IFC hashes matched. The combined geometry audit covers 169 representatives and 5051 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 169 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.3 continuation. Expand standard-duty coiled spring pins

Add the full ISO 8750:2007 diameter and length series to the shared coiled-pin command. Compare the existing Ø6 × 30 mm representative's free diameter and strip section with the chart and verify regeneration against the existing IFC. [ISO 8750:2007](https://www.iso.org/standard/40660.html), [English drawing](https://cdn.standards.iteh.ai/samples/25505/f39f4be5bfcb4ae79323853380e41975/SIST-EN-ISO-8750-2009.pdf#page=9), [Commercial length and section chart](https://cdn.standards.iteh.ai/samples/40660/d2b396e4730e4dcba331f1c4bfb14ed5/ISO-8750-2007.pdf#page=6)

The `coiled-spring-pin` command now generates all 292 ISO 8750:2007 commercial diameter and length pairs from Ø0.8 to Ø20 mm, plus 20 mm steps above 200 mm. It supports the St, A and C material designations. The existing Ø6 × 30 mm draft keeps the same mesh, including its selected Ø6.40 mm free diameter within the listed 6.25–6.50 mm range. Other diameters use the lower free diameter limit. The models use a selected spiral and radial separation, with trimmed lead-ins as a swaged shape approximation. Independent IFC readback verified all 292 commercial geometries and one 220 mm model per diameter, including a mid-length section check for coil clearance. The material options passed the script generator, and the previous local recipe retained its script and receipt. [Dimensional series](https://cdn.standards.iteh.ai/samples/40660/d2b396e4730e4dcba331f1c4bfb14ed5/ISO-8750-2007.pdf#page=6)

### Item 5 continuation. ISO 8750 catalogue verification

The staged catalogue contains 169 proposals. All 169 representative IFC hashes matched. The combined geometry audit covers 169 representatives and 5359 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 169 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. UPN tapered-flange channels

Use the EN 10365:2017 UPN schedule and the ArcelorMittal section and taper tables. Model both flange slope regimes and the root and toe radii. Verify all 18 designations against the tabulated area, and stage one representative with a user-selectable cut length. The 2026 edition adds sizes across the standard. This recipe uses the documented 2017 UPN series. [DIN EN 10365:2017-05](https://www.dinmedia.de/en/standard/din-en-10365/256887762), [Section table](https://orangebook.arcelormittal.com/node/265), [Flange measurement and slope](https://orangebook.arcelormittal.com/node/162), [DIN EN 10365:2026-09](https://www.dinmedia.de/de/norm/din-en-10365/402764281)

The `steel-open-section` command now generates all 18 UPN sections from UPN 50 to UPN 400 with a caller-selected cut length. The 8% flange slope applies through UPN 300 and the 5% slope begins at UPN 320. Each branch uses its specified flange-thickness datum and both catalogued fillet radii. The sole UPN 160 representative is 320 mm long. IFC readback verified closed geometry, height, width, the sloped faces and root and toe radii. It also checked the complete series at 100 and 6500 mm lengths. Maximum cross-sectional area deviation was 0.371% against the rounded manufacturer values. The previous steel section scripts and receipts matched. [ArcelorMittal section table](https://orangebook.arcelormittal.com/node/265), [Flange measurement and slope](https://orangebook.arcelormittal.com/node/162)

### Item 5 continuation. UPN catalogue verification

The staged catalogue contains 170 proposals, comprising 166 additions and four improvements to existing records. All other 169 representative IFC hashes matched. The combined geometry audit covers 170 representatives and 5395 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 170 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. IPN tapered-flange I sections

Implement the EN 10365:2017 IPN series from the manufacturer drawing and section table. Model the 14% inner flange slopes, thickness at one quarter of overall flange width from the toe, and all root and toe radii. Compare the IFC end areas to the source areas and use one physical representative. [DIN EN 10365:2017-05](https://www.dinmedia.de/en/standard/din-en-10365/256887762), [ArcelorMittal drawing and section properties](https://amprojects-b5.aware.be/repository/FS/Brochures/Sections-merchant-bars-brochure.pdf#page=88)

The `steel-open-section` command now generates all 21 IPN sections from IPN 80 to IPN 600 and accepts a caller-selected cut length. The one IPN 180 representative is 400 mm long. Its 14% inner flange slopes use the thickness datum one quarter of overall flange width from the toes. The model includes both catalogued fillet radii. Independent IFC readback verified closed geometry, section envelope, all sloped faces and radii at 100 and 6500 mm lengths across the complete series. The maximum section area deviation was 0.353% against the rounded manufacturer values. The previous steel section scripts and receipts matched. [ArcelorMittal drawing and section properties](https://amprojects-b5.aware.be/repository/FS/Brochures/Sections-merchant-bars-brochure.pdf#page=88)

### Item 5 continuation. IPN catalogue verification

The staged catalogue contains 171 proposals, comprising 167 additions and four improvements to existing records. All other 170 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 5437 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand parallel-flange IPE beams

Use the manufacturer dimensions for the EN 10365:2017 IPE series, including IPE A, AA, O, V and the IPE 750 weight designations where tabulated. Validate each profile against the listed section area and preserve the existing IPE 100 representative if it regenerates the same geometry. [DIN EN 10365:2017-05](https://www.dinmedia.de/en/standard/din-en-10365/256887762), [ArcelorMittal IPE dimensions](https://amprojects-b5.aware.be/repository/FS/Brochures/Sections-merchant-bars-brochure.pdf#page=46)

The `steel-open-section` command now generates all 73 IPE designations in the manufacturer tables, with a caller-selected cut length. The 300 mm IPE 100 representative regenerates the same mesh and keeps its IFC and preview bytes. The five IPE 750 weight variants use the Orange Book's 17 mm root radius. The brochure lists 20 mm, and the 17 mm geometry agrees with the listed section areas. IFC readback verified all 73 sections at 100 and 6500 mm lengths, including the parallel flange dimensions, web thickness, root radii, and section areas. The maximum measured area deviation was 0.588% against the rounded manufacturer values. The previous steel section scripts and receipts matched. [ArcelorMittal IPE 750 section properties](https://orangebook.arcelormittal.com/index.php/node/232)

### Item 5 continuation. IPE catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 5583 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand parallel-flange UPE channels

Add all UPE designations from the EN 10365:2017 manufacturer schedule. Verify width, depth, parallel flange thickness, web, root radius and area at different cut lengths. Connect the existing UPE 100 draft to the tracked recipe. [DIN EN 10365:2017-05](https://www.dinmedia.de/en/standard/din-en-10365/256887762), [ArcelorMittal UPE section table](https://orangebook.arcelormittal.com/node/253)

The `steel-open-section` command now generates all 14 UPE designations from UPE 80 to UPE 400 with a caller-selected cut length. The 300 mm UPE 100 draft regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback verified all 14 sections at 100 and 6500 mm lengths, including the envelope, web thickness, parallel flange thickness, root radii and section area. The maximum measured area deviation was 0.280% against the rounded manufacturer values. The previous steel section scripts and receipts matched. [ArcelorMittal dimensional drawing](https://amprojects-b5.aware.be/repository/FS/Brochures/Sections-merchant-bars-brochure.pdf#page=92)

### Item 5 continuation. UPE catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 5611 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand wide-flange HE sections

Use the EN 10365:2017 manufacturer schedule to add HE sizes with letter and mass designations. Verify the flange and web thicknesses, root radii, nominal areas and cut lengths. Connect the existing HE 100 A draft to the tracked recipe. [DIN EN 10365:2017-05](https://www.dinmedia.de/en/standard/din-en-10365/256887762), [ArcelorMittal HE dimensional tables](https://amprojects-b5.aware.be/repository/FS/Brochures/Sections-merchant-bars-brochure.pdf#page=52), [Orange Book section properties](https://orangebook.arcelormittal.com/node/16)

The `steel-open-section` command now generates all 124 HE designations in the manufacturer tables, including AA, A, B, C and M forms and sections named by nominal mass per metre. The existing 300 mm HE 100 A draft regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback verified all 124 sections at 100 and 6500 mm lengths, including the envelope, nominal web and flange dimensions, root radii, and section areas. The maximum measured area deviation was 0.219% against the rounded manufacturer values. The previous steel section scripts and receipts matched. [ArcelorMittal HE series](https://amprojects-b5.aware.be/repository/FS/Brochures/Sections-merchant-bars-brochure.pdf#page=52)

### Item 5 continuation. HE catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 5859 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand steel angles

Extend the EN 10056-1:2017 angle recipe across the reviewed equal and unequal ArcelorMittal profiles and the additional small sizes in the standards preview. Check leg orientation, thickness, nominal heel and toe radii and area at different cut lengths. Connect the existing L 50 × 50 × 5 draft to the tracked recipe. [DIN EN 10056-1:2017-06](https://www.dinmedia.de/en/standard/din-en-10056-1/256887676), [Equal-leg sections](https://orangebook.arcelormittal.com/node/220), [Unequal-leg sections](https://orangebook.arcelormittal.com/node/225), [Standard preview](https://preview.sist.si/sist-preview/39755/0657aceb486b4229b5f56a363891638a/SIST-EN-10056-1-2017.pdf#page=8)

The `steel-open-section` command now generates 230 documented steel angles, including 32 unequal-leg designations, with a caller-selected cut length. The 300 mm L 50 × 50 × 5 draft regenerates the same mesh and keeps its IFC and preview bytes. The larger sections with explicitly specified outside corner radii use the separate manufacturer drawing. Thirteen sections use a reduced modeled toe radius to fit within the selected leg thickness. Their recipes retain the sourced radius. IFC readback verified all 230 sections at 100 and 6500 mm lengths, checking the leg geometry, the radiused roots and edges and the section areas. The maximum measured area deviation was 0.651% against the rounded source values. All previous steel section scripts and receipts matched. [Equal-leg dimensions](https://orangebook.arcelormittal.com/node/220), [Unequal-leg dimensions](https://orangebook.arcelormittal.com/node/225)

### Item 5 continuation. EN 10056-1 catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 6319 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand equal-flange steel tees

Use the EN 10055:1995 technical drawing and size schedule for T30 through T140. Check the stem and flange tapers, the three radii and nominal areas. Connect the existing T50 draft to the tracked recipe. [DIN EN 10055:1995-12](https://www.dinmedia.de/en/standard/din-en-10055/2689665), [Eurometals dimensioned table](https://eurometals-steel.de/images/em_pdfs/EUROMETALS-Catalogue.pdf#page=19)

The `steel-open-section` command now generates all ten sizes in the sourced Eurometals equal-flange tee schedule, from T30 to T140, with a caller-selected cut length. The 300 mm T50 draft regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback verified all ten sizes at 100 and 6500 mm lengths, checking the two 2% slopes, the root, flange toe and stem tip radii and the section areas. The maximum measured area deviation was 0.331% against the rounded manufacturer values. The previous steel section scripts and receipts matched. [Eurometals dimensioned table](https://eurometals-steel.de/images/em_pdfs/EUROMETALS-Catalogue.pdf#page=19)

### Item 5 continuation. EN 10055 catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 6339 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand round steel bars

Use EN 10060:2003 Tables 1 and 2 for preferred diameters and the precision stock sizes used for fasteners. Record the normal and P diameter deviations as metadata, verify the tables against the generated area, and cover the provision for ordered diameters above 250 mm. Connect the existing Ø20 mm draft to the tracked recipe. [DIN EN 10060:2004-02](https://www.dinmedia.de/en/standard/din-en-10060/63765830), [Table 1](https://regbar.com/wp-content/uploads/2019/09/EN-10060-2003.pdf#page=8), [Table 1 continuation and Table 2](https://regbar.com/wp-content/uploads/2019/09/EN-10060-2003.pdf#page=9)

The `steel-bar` command now generates the 58 preferred EN 10060:2003 round diameters and the 17 additional precision diameters. It accepts ordered diameters above 250 mm and records the applicable nominal diameter deviations. The CAD uses a 96-sided cylinder and caller-selected cut length. The 160 mm long Ø20 draft regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback verified all 75 listed sizes and test diameters of 260 and 315 mm at 100 and 6500 mm lengths. It checked the nominal diameter, geometric facet area, source area, and theoretical table mass. Legacy steel bar datasets retained their scripts and receipts. [EN 10060 diameter and tolerance tables](https://regbar.com/wp-content/uploads/2019/09/EN-10060-2003.pdf#page=9)

### Item 5 continuation. EN 10060 catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 6493 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand square steel bars

Use EN 10059:2003 preferred section sizes and corner-radius limits. Add an optional rounded longitudinal corner profile with a validated radius. Verify the square side, cut length and area, and retain the existing square bar representative. [DIN EN 10059:2004-02](https://www.dinmedia.de/en/standard/din-en-10059/63765814), [Preferred sizes](https://apex-metal.ru/gost/sort/EN_10059-2003.pdf#page=7), [Corner radii and side deviations](https://bssa.org.uk/bssa_articles/tolerances-to-bs-en-10059-for-hot-rolled-square-stainless-steel-bars/)

The `steel-bar` command now generates all 33 EN 10059:2003 square bar sizes from 8 to 150 mm. The user can set the cut length and select `--corner-radius-mm` up to the limit for the specified square side. The existing 20 mm square × 160 mm draft keeps its nominal square geometry and original IFC and preview bytes. Independent IFC readback verified all 33 sizes with sharp corners and with two rounded-corner settings at 100 and 6500 mm lengths. It verified the side, radius, end area and mass from the nominal area. The command rejected a radius above the source limit before export, and the previous steel bar recipes retained their scripts and receipts. [EN 10059 dimensions](https://apex-metal.ru/gost/sort/EN_10059-2003.pdf#page=7), [Corner radii](https://bssa.org.uk/bssa_articles/tolerances-to-bs-en-10059-for-hot-rolled-square-stainless-steel-bars/)

### Item 5 continuation. EN 10059 catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 6625 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand hexagonal steel bars

Use EN 10061:2003 table dimensions, side deviations and corner radius limits. Add rounded-corner generation for the 30 preferred across-flats dimensions and update the existing AF19 draft. Verify opposite faces, nominal length, rounded perimeter and section area. [BS EN 10061:2003](https://knowledge.bsigroup.com/products/hot-rolled-hexagon-steel-bars-for-general-purposes-dimensions-and-tolerances-on-shape-and-dimensions), [Preferred dimensions and mass](https://www.scribd.com/document/510559991/EN-10061-2003-Extracto-Tolerancias-Hexagonais), [Corner radii and width deviations](https://bssa.org.uk/bssa_articles/tolerances-to-bs-en-10061-for-hot-rolled-hexagon-stainless-steel-bars/)

The `steel-bar` command now generates all 30 preferred EN 10061:2003 hexagonal section sizes from 13 to 103 mm across flats. It accepts a cut length and an optional `--corner-radius-mm` up to the size-specific limit. The existing AF19 × 160 mm draft keeps its IFC and preview bytes. Independent IFC readback verified all sizes at 100 and 6500 mm with sharp corners and with two permitted radii. It checked the opposite faces, radii, nominal area, end area and theoretical mass. An excess radius was rejected before export. [Preferred dimensions and mass](https://www.scribd.com/document/510559991/EN-10061-2003-Extracto-Tolerancias-Hexagonais), [Corner radii and width deviations](https://bssa.org.uk/bssa_articles/tolerances-to-bs-en-10061-for-hot-rolled-hexagon-stainless-steel-bars/)

### Item 5 continuation. EN 10061 catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 6745 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand flat steel bars and wide flats

Use the EN 10058:2018 preferred width and thickness combinations and default dimensional deviations in Tables 1 and 2. Verify each cross-section and cut length in IFC. Retain the 40 × 8 mm representative for the flat profile. The geometry uses the nominal rectangular envelope with square longitudinal corners and a caller-selected cut length. [DIN EN 10058:2019-02](https://www.dinmedia.de/en/standard/din-en-10058/293454414), [Preferred cross-sections](https://cdn.standards.iteh.ai/samples/64327/193669ce71dd44dcb6a215115e681d31/SIST-EN-10058-2019.pdf#page=7), [Permissible deviations](https://cdn.standards.iteh.ai/samples/64327/193669ce71dd44dcb6a215115e681d31/SIST-EN-10058-2019.pdf#page=9)

The `steel-bar` command now generates all 215 preferred EN 10058:2018 sections, including 34 wide flats. The 40 × 8 × 160 mm draft keeps its IFC and preview bytes. Independent IFC readback verified all designations at 100 and 6500 mm lengths, checking both end areas, width, thickness, length and closed topology. The generator provides theoretical mass from the nominal area and 7850 kg/m³ density. The published masses for 35 × 4, 60 × 4, 70 × 4 and 130 × 60 mm differ from that calculation by more than 0.6%. The audit records both values for each discrepancy. The command rejected an unlisted width and thickness pair, and all previous bar recipes retained their scripts and receipts. [EN 10058 Tables 1 and 2](https://cdn.standards.iteh.ai/samples/64327/193669ce71dd44dcb6a215115e681d31/SIST-EN-10058-2019.pdf#page=7)

### Item 5 continuation. EN 10058 catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 7175 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand hot-finished circular hollow steel sections

Use all diameter and wall-thickness pairs in EN 10210-2:2019 Annex B Table B.1. Verify the IFC envelope, nominal wall, open bore, length and end areas using Annex A.2. Keep the existing CHS 48.3 × 3.2 mm catalogue representative and use the same generator for every listed section. [DIN EN 10210-2:2019-07](https://www.dinmedia.de/en/standard/din-en-10210-2/306846700), [EN 10210-2 Annex A.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=14), [Table B.1](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=19)

The `steel-tube` command now generates all 230 diameter and wall pairs in Table B.1, from 21.3 to 1219 mm outside diameter, at a caller-selected cut length. Sculta extrudes the hot-finished steel profiles with their bores defined in the section plane. This removed a Boolean export failure for the 76.1 × 2.6 × 6500 mm circular section and eliminated the Boolean triangulation error on measured end sections. The CHS 48.3 × 3.2 × 240 mm representative was regenerated with the new method and retains its draft entry. Independent IFC readback verified all 230 sections at 100 and 6500 mm for outside diameter, bore, cap area, length and closed topology. Annex A.2 dimensions for CHS 323.9 × 30 yield 27,699 mm² and 217.44 kg/m. The B.1 row gives 28,300 mm² and 222 kg/m. The geometry follows the specified diameter and wall thickness. [Annex A.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=14), [Table B.1](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=19), [CHS 323.9 × 30 row](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=22)

### Item 5 continuation. EN 10210-2 circular hollow section catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 7635 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand hot-finished square hollow steel sections

Use the EN 10210-2:2019 Table B.2 side and wall-thickness pairs. Model the Annex A.3 calculation radii of 1.5 times the nominal wall outside and one wall thickness inside. Keep the existing 50 × 50 × 4 mm representative entry and verify the full series for bore, side, wall, corner radii, cut length and end areas. [Annex A.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=15), [Table B.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=27)

The `steel-tube` command now generates all 143 square hollow sections in Table B.2, from 40 to 400 mm sides, at any positive cut length accepted by the exporter. The 50 × 50 × 4 × 240 mm representative was regenerated with the bore defined in the section plane and retains its draft entry. IFC readback at 100 and 6500 mm verified both outside sides, wall thickness, the inner and outer corner radii, both cap areas, the open bore and closed topology for all 143 designations. All nominal areas and theoretical masses agreed within 0.6% with the rounded source values. [Table B.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=27)

### Item 5 continuation. EN 10210-2 square hollow section catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 7921 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand hot-finished rectangular hollow steel sections

Use all Table B.3 long side, short side and wall combinations. Check the printed continuations across page breaks and compare theoretical section properties from Annex A.3 with the listed values. Preserve the 90 × 50 × 4 mm representative entry. [Annex A.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=15), [Table B.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=32)

The `steel-tube` command now generates all 171 rectangular hollow sections listed in Table B.3. The 90 × 50 × 4 × 240 mm representative was regenerated with the bore defined in the section plane and retains its draft entry. IFC readback at 100 and 6500 mm verified both outside sides, wall thickness, both corner radii, both cap areas, the open bore and closed topology for all 171 designations. Four sizes have a tangential bore at the short side. For RHS 80 × 40 × 12.5, the generator uses a 7.5 mm inner radius to fit the 15 mm nominal bore dimension and records the Annex A.3 calculation radius of 12.5 mm separately. The audit records 12 rows whose printed mass or section area differs from the Annex A.3 calculation by more than 0.6%. [Annex A.3 and Table B.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=32)

### Item 5 continuation. EN 10210-2 rectangular hollow section catalogue verification

The staged catalogue contains 171 proposals. All 171 representative IFC hashes matched. The combined geometry audit covers 171 representatives and 8263 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 171 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add hot-finished elliptical hollow steel sections

Use all Table B.4 major-axis, minor-axis and wall-thickness designations. Generate nested ellipses as specified by the Annex A.4 calculation section, with the wall dimension applied at the axes. Use one 200 × 100 × 8 mm representative and a caller-selected cut length for the full range. Verify the closed hollow geometry, axis dimensions and end-section areas in IFC. [Annex A.4](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=17), [Table B.4](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=41), [Table B.4 continuation](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=42)

The `steel-tube` command now generates all 42 Table B.4 elliptical hollow sections, from 120 × 60 to 480 × 240 mm. The draft catalogue has one 200 × 100 × 8 × 240 mm representative. The model uses the Annex A.4 nominal section with an elliptical bore. The nominal wall dimension applies along the two axes. Independent IFC readback at 100 and 6500 mm verified the inside and outside axes, end areas, length and closed topology for all 42 designations. All nominal areas and theoretical masses agreed within 0.6% with the rounded source values. All earlier EN 10210-2 and aluminium tube scripts and geometry metadata matched the preceding implementation. [Annex A.4](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=17), [Table B.4](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10210-2-2019.pdf#page=41)

### Item 5 continuation. EN 10210-2 elliptical hollow section catalogue verification

The staged catalogue contains 172 proposals. All 172 representative IFC hashes matched. The combined geometry audit covers 172 representatives and 8347 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 172 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add cold-formed circular hollow steel sections

Use EN 10219-2:2019 Table B.1 for the cold-formed diameter and wall-thickness schedule and apply the Annex A.2 circular nominal section. Add the cold-formed recipe to the circular tube companion under the existing representative entry. Model the nominal inside and outside diameters across the requested cut length. [SS-EN 10219-2:2019](https://www.sis.se/en/produkter/metallurgy/iron-and-steel-products/steel-profiles/ss-en-10219-22019/), [Annex A.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=14), [Table B.1](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=19)

The `steel-tube` command now generates all 221 circular sections in the EN 10219-2:2019 Table B.1 range, from 21.3 to 1219 mm outside diameter. Sculta generates the nominal smooth bore and square cut ends from the specified diameter, wall and length. Independent IFC readback at 100 and 6500 mm verified the outside diameter, bore, both end areas, length and closed topology for all 221 designations. All calculated areas and masses were within 0.6% of the rounded table values. The existing circular tube companion includes the cold-formed regeneration command. The 148 designations common to both standards generate identical section geometry. [Annex A.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=14), [Table B.1](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=19)

### Item 5 continuation. EN 10219-2 circular hollow section catalogue verification

The staged catalogue contains 172 proposals. All 172 representative IFC hashes matched. The combined geometry audit covers 172 representatives and 8789 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 172 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add cold-formed square hollow steel sections

Use all EN 10219-2:2019 Table B.2 square side and wall combinations. Implement the three Annex A.3 calculation corner-radius bands. Verify the effect of those bands on end-section geometry and retain one representative of the cold-formed corner profile. [Annex A.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=15), [Table B.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=26)

The `steel-tube` command now generates all 142 square hollow sections in EN 10219-2:2019 Table B.2, from 20 to 400 mm sides. The draft representative is SHS 100 × 100 × 8 × 240 mm, with 20 mm outside and 12 mm inside radii. Independent IFC readback at 100 and 6500 mm verified all sections for width, wall, the Annex A.3 corner radii, both end areas, length and an open bore in a closed wall mesh. The nominal areas and theoretical masses were within 0.6% of the rounded table values. [Annex A.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=15), [Table B.2](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=26)

### Item 5 continuation. EN 10219-2 square hollow section catalogue verification

The staged catalogue contains 173 proposals. All 173 representative IFC hashes matched. The combined geometry audit covers 173 representatives and 9073 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 173 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add cold-formed rectangular hollow steel sections

Use all EN 10219-2:2019 Table B.3 rectangular side and wall combinations. Reuse the Annex A.3 calculation corner radii and check the printed width and thickness values against the theoretical area. Use one representative to show the distinctly rounded cold-formed rectangular section. [Annex A.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=15), [Table B.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=32)

The `steel-tube` command now generates all 163 EN 10219-2:2019 Table B.3 rectangular hollow sections, from 40 × 20 through 400 × 300 mm. The draft representative is RHS 150 × 100 × 10 × 240 mm, with 25 mm outside and 15 mm inside radii. Independent IFC readback at 100 and 6500 mm verified both outside sides, wall, corner radii, both end areas, length and closed topology around an open bore for all 163 designations. All nominal areas and theoretical masses were within 0.6% of the rounded table values. [Table B.3](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=32)

### Item 5 continuation. EN 10219-2 rectangular hollow section catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9399 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add cold-formed elliptical hollow steel sections

Use the EN 10219-2:2019 Table B.4 ellipse and wall combinations. Reuse the Annex A.4 nested ellipse geometry and add the cold-formed recipe to the existing elliptical tube companion. Verify the shape and both fitting axes directly from the exported IFC. [Annex A.4](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=17), [Table B.4](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=41), [Table B.4 continuation](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=42)

The `steel-tube` command now generates all 35 elliptical hollow sections in EN 10219-2:2019 Table B.4, from 120 × 60 through 480 × 240 mm. Each of the 35 sections uses the same geometry as its overlapping hot-finished designation, and the existing elliptical tube companion includes the cold-formed regeneration command. IFC readback at 100 and 6500 mm verified the inside and outside axes, end areas, length and closed topology around an open bore for all 35 designations. All nominal areas and theoretical masses were within 0.6% of the rounded table values. [Table B.4](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=41), [Continuation](https://www.botopsteelpipes.com/wp-content/uploads/2024/08/EN-10219-2-2019.pdf#page=42)

### Item 5 continuation. EN 10219-2 elliptical hollow section catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9469 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand extruded aluminium round tubes

Use the die codes and nominal dimensions in Aliplast's published standard-profile catalogue, section 1.3. Apply the same Sculta bore extrusion as the circular steel tube recipes. Retain the M1.90242 draft entry and compare the generated areas with the published masses. [Aliplast round tube drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=6)

The `aluminium-tube` command now generates all 75 round-tube dies in Aliplast's 2021 section 1.3, from 16 to 182 mm outside diameter. The M1.90242 representative was regenerated with the direct bore extrusion and retains its draft entry. IFC readback at 100 and 6500 mm verified outside diameter, bore, end areas, length and closed topology for all listed dies. The nominal perimeters and calculated aluminium masses per metre were within 0.6% of the rounded catalogue values. [Aliplast round tube drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=6)

### Item 5 continuation. Aliplast round tube catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9619 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand extruded aluminium square tubes

Use the die dimensions and separate Ra and Rb corner radii from section 1.4 of Aliplast's published standard-profile catalogue. Verify the outer radius using the tabulated perimeter and check the inside radius using the drawing and nominal section area. Retain the M1.90024 draft entry. [Aliplast square tube drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=7)

The `aluminium-tube` command now generates all 31 square-tube dies in Aliplast's 2021 section 1.4, from 20 to 150 mm sides. The profiles use the Ra bore corner radii and Rb outside corner radii. The regenerated M1.90024 representative retains its draft entry. IFC readback at 100 and 6500 mm verified both sides, the wall, both radii, both end areas, length and closed topology around the open bore. The nominal perimeters and calculated aluminium masses per metre were within 0.6% of the rounded catalogue values. [Aliplast square tube drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=7)

### Item 5 continuation. Aliplast square tube catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9681 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand extruded aluminium rectangular tubes

Use the die sizes, wall thicknesses and Ra and Rb radii in section 1.5 of the Aliplast 2021 catalogue. Verify the cross-section, bore, perimeter and area using independent IFC readback and the printed schedule. Retain the M1.90006 representative entry. [Aliplast rectangular tube drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=8)

The `aluminium-tube` command now generates all 50 rectangular-tube dies in Aliplast's 2021 section 1.5, from 15 × 10 through 200 × 100 mm. The regenerated M1.90006 representative retains its draft entry. IFC readback at 100 and 6500 mm verified both outside sides, wall, each corner radius, end areas, length and closed topology around the open bore. The nominal perimeter agreed within 0.6% with all 50 published values. M1.90381 has a calculated mass of 2.333 kg/m from the nominal section at 2700 kg/m³. The catalogue gives 2.419 kg/m. The other 49 masses agreed within 0.6%. [Aliplast rectangular tube drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=8)

### Item 5 continuation. Aliplast rectangular tube catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9781 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand extruded aluminium equal and unequal angles

Use both L-profile die schedules in sections 1.1 and 1.2 of the Aliplast 2021 standard-profile catalogue. Model the listed radii at their drawing locations, including the independent toe radii. Keep the existing M1.90019 L-profile representative entry. Verify both legs, their thicknesses, all corners, section area and cut length. [Equal leg drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=4), [Unequal leg drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=5)

The `aluminium-open-section` command now generates 19 equal-leg and 35 unequal-leg angles. Each listed corner radius is applied to its drawing location. The existing M1.90019 representative regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback at 100 and 6500 mm verified both leg dimensions, the specified thicknesses and radii, both end areas, length and closed topology for all 54 dies. All nominal perimeters and calculated aluminium masses per metre were within 0.6% of the rounded catalogue values. [Equal leg drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=4), [Unequal leg drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=5)

### Item 5 continuation. Aliplast angle catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9889 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 source correction. Aliplast M1.90381 two-cell tube

The 2025 die drawing identifies the centre web in M1.90381 and explains the mass difference from the earlier single-bore geometry. Add two through cells. Use the tabulated 2 mm nominal wall for the centre web and apply the 2021 Ra radius to both cell profiles. Record these two CAD assumptions because the centre web and its local radii have no separate dimensions in the drawings. [2021 rectangular tube schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=8), [2025 two-cell drawing](https://aliplastextrusion.pl/wp-content/uploads/2025/06/Katalog-profili-standardowych-Extrusion.pdf#page=23)

IFC readback at 100, 160 and 6500 mm verified both through cells, the 2 mm centre web, both ends and the 200 × 20 mm outside dimensions. The revised nominal mass is 2.420 kg/m, within 0.05% of the published 2.419 kg/m. The other 1302 checked tube scripts and geometry metadata matched the preceding implementation. The M1.90006 representative and its IFC hash stay the same. The staged catalogue build, sync, Jekyll site generation, both search engines, routes and raw links passed for all 174 drafts. The geometry audit covers 9892 additional IFC variants. [2025 two-cell drawing](https://aliplastextrusion.pl/wp-content/uploads/2025/06/Katalog-profili-standardowych-Extrusion.pdf#page=23)

### Item 4.5 continuation. Expand extruded aluminium channels

Use the die schedule in section 1.6 of the Aliplast 2021 catalogue and the 20 mm revised outside width for M1.90319 in the 2025 catalogue. Apply the different root, toe and outside radii at their labeled corners. Verify the channel opening, both web and flange thicknesses, both ends and the cut length. Retain the M1.90367 representative entry. [2021 channel drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=9), [2025 revised width](https://aliplastextrusion.pl/wp-content/uploads/2025/06/Katalog-profili-standardowych-Extrusion.pdf#page=6)

The `aluminium-open-section` command now generates all 43 Aliplast 2021 channel dies. The M1.90367 representative regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback at 100 and 6500 mm verified the open section, nominal sides, web and base thicknesses, all corner radii, both end areas, length and closed topology. With the revised M1.90319 width of 20 mm, all nominal perimeters and calculated aluminium masses agreed within 0.6% with the rounded published values. [2021 channel drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=9), [2025 revised width](https://aliplastextrusion.pl/wp-content/uploads/2025/06/Katalog-profili-standardowych-Extrusion.pdf#page=6)

### Item 5 continuation. Aliplast channel catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9978 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand extruded aluminium tees

Use the die schedule in section 1.7 of the Aliplast 2021 catalogue to generate the width, height, web, flange and separate corner radii. Verify the cross-section, both ends and cut length. Retain the M1.90126 representative entry. [Aliplast tee drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=10)

The `aluminium-open-section` command now generates all seven Aliplast 2021 tee dies. The M1.90126 representative regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback at 100 and 6500 mm verified width, height, web and flange thickness, all corner radii, both end areas, length and closed topology. All nominal perimeters and calculated aluminium masses per metre were within 0.6% of the rounded catalogue values. [Aliplast tee drawing and schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=10)

### Item 5 continuation. Aliplast tee catalogue verification

The staged catalogue contains 174 proposals. All 174 representative IFC hashes matched. The combined geometry audit covers 174 representatives and 9992 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 174 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add round extruded aluminium bars

Use the Aliplast 2021 round bar die schedule for nominal diameters and theoretical mass comparison. Add the `aluminium-bar` generator with a caller-selected cut length. Use one M1.90135 diameter 18 mm representative. EN 755-3:2008 is the dimensional tolerance reference for extruded round bars. [Aliplast round bar drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=12), [DIN EN 755-3:2008-06](https://www.dinmedia.de/en/standard/din-en-755-3/102909507)

The `aluminium-bar` command now generates all nine round bar dies, from diameter 9.6 to 70 mm. The draft representative is M1.90135 diameter 18 × 160 mm. Independent IFC readback at 100 and 6500 mm verified the diameter, cut length, both end areas and closed solid topology. Every nominal perimeter and calculated aluminium mass agreed within 0.6% with the rounded Aliplast values. [Aliplast round bar drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=12)

### Item 5 continuation. Aliplast round bar catalogue verification

The staged catalogue contains 175 proposals. All 175 representative IFC hashes matched. The combined geometry audit covers 175 representatives and 10010 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 175 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add square extruded aluminium bars

Use Aliplast's published square-bar die schedule for nominal sides and radii. Include the corrected 0.3 mm corner radius for M1.90166 from the 2025 catalogue. Provide one M1.90043 20 mm square representative. EN 755-4:2008 is the dimensional tolerance reference. [Nominal square bar drawing](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=12), [Revised corner radius](https://aliplastextrusion.pl/wp-content/uploads/2025/06/Katalog-profili-standardowych-Extrusion.pdf#page=16), [DIN EN 755-4:2008-06](https://www.dinmedia.de/en/standard/din-en-755-4/102909548)

The `aluminium-bar` command now generates all four square bar dies from the 2021 schedule, with sides of 15, 20, 30 and 40 mm. The draft representative is M1.90043, 20 × 20 × 160 mm. Independent IFC readback at 100 and 6500 mm verified both sides, the corner radius, cut length, both end areas and closed solid topology. Every nominal perimeter and theoretical mass agreed within 0.6% with the rounded Aliplast values. [Square bar schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=12), [Revised corner radius](https://aliplastextrusion.pl/wp-content/uploads/2025/06/Katalog-profili-standardowych-Extrusion.pdf#page=16)

### Item 5 continuation. Aliplast square bar catalogue verification

The staged catalogue contains 176 proposals. All 176 representative IFC hashes matched. The combined geometry audit covers 176 representatives and 10018 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 176 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add flat extruded aluminium bars

Use Aliplast's published rectangular-bar die schedule for width, thickness and corner radius. Provide one M1.90152 60 × 10 mm representative. EN 755-5:2008 is the dimensional tolerance reference. Verify the catalogue cross-section and theoretical mass directly from the nominal geometry. [Aliplast rectangular bar schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=11), [DIN EN 755-5:2008-06](https://www.dinmedia.de/en/standard/din-en-755-5/102909580)

The `aluminium-bar` command now generates all 55 rectangular bar dies in the 2021 schedule. The draft representative is M1.90152, 60 × 10 × 160 mm. Independent IFC readback at 100 and 6500 mm verified both sides, the corner radius, cut length, both end areas and closed topology. The 40 × 20 mm M1.90156 nominal geometry gives 2.159 kg/m at 2700 kg/m³, against a published 2.116 kg/m. The other 54 masses and all 55 perimeters agree within 0.6% with the rounded catalogue values. [Aliplast rectangular bar schedule](https://aliplastextrusion.pl/wp-content/uploads/2021/08/Aliplast-Extrusion-Catalogue-of-Standard-Profiles-08.2021.pdf#page=11)

### Item 5 continuation. Aliplast flat bar catalogue verification

The staged catalogue contains 177 proposals. All 177 representative IFC hashes matched. The combined geometry audit covers 177 representatives and 10128 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 177 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Add EN 1313-1 sawn softwood sizes

Use the traditional imperial-derived and metric schedules in Clause 7 of EN 1313-1:2010. Store each thickness and width combination once and record the applicable series. Report dimensional deviations at the standard's reference moisture content of 20%. Allow a caller-selected cut length and add the recipe to the existing sawn timber draft. [DIN EN 1313-1:2010-05](https://www.dinmedia.de/en/standard/din-en-1313-1/120813414), [Preferred cross-sections and dimensional deviations](https://cdn.standards.iteh.ai/samples/29625/dabaf5763eef482786859beb0364d9a3/SIST-EN-1313-1-2010.pdf#page=7)

The `timber-section` command now generates all 56 distinct EN 1313-1:2010 target cross-sections in Clause 7. Tables 1 and 2 give 18 imperial-derived and 41 metric sections, with three shared sizes. The receipt gives the correct asymmetric deviations for the thickness and face width at the 20% reference moisture content. The existing 50 × 150 × 2400 mm draft retains its IFC and preview bytes. Independent IFC readback at 100 and 6500 mm verified both cross-section dimensions, cut length, both end areas and closed solid topology. [Clause 7 tables and permitted deviations](https://cdn.standards.iteh.ai/samples/29625/dabaf5763eef482786859beb0364d9a3/SIST-EN-1313-1-2010.pdf#page=7)

### Item 5 continuation. EN 1313-1 sawn timber catalogue verification

The staged catalogue contains 177 proposals. All 177 representative IFC hashes matched. The combined geometry audit covers 177 representatives and 10240 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 177 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand square-edged planed timber

Use the explicit four-sided planed timber size table in Svenskt Trä's Lathunden. Report EN 336:2013 class 2 cross-sectional deviations for structural timber at 20% reference moisture. Keep the existing 45 × 145 mm representative and a caller-selected cut length. [Svenskt Trä planed timber table](https://www.svenskttra.se/siteassets/5-publikationer/pdfer/st-lathunden-2021-med-utvik.pdf#page=61), [EN 336:2013 class 2 deviations](https://cdn.standards.iteh.ai/samples/35875/cc31ae44d22b4e2087881c59d9a67c15/SIST-EN-336-2013.pdf#page=8)

The `timber-section` command now generates all 37 explicit square-edged planed cross-sections in the Svenskt Trä size table. The receipts give the structural timber class 2 deviations at 20% reference moisture. The 45 × 145 × 2400 mm representative regenerates the same mesh and keeps its IFC and preview bytes. Independent IFC readback at 100 and 6500 mm verified both cross-section dimensions, cut length, both end areas and closed solid topology. [Svenskt Trä planed timber table](https://www.svenskttra.se/siteassets/5-publikationer/pdfer/st-lathunden-2021-med-utvik.pdf#page=61), [EN 336:2013 class 2](https://cdn.standards.iteh.ai/samples/35875/cc31ae44d22b4e2087881c59d9a67c15/SIST-EN-336-2013.pdf#page=8)

### Item 5 continuation. Planed timber catalogue verification

The staged catalogue contains 177 proposals. All 177 representative IFC hashes matched. The combined geometry audit covers 177 representatives and 10314 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 177 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.5 continuation. Expand rectangular glulam beams

Use the explicit section and strength combinations in Schneider's EN 14080:2013 glulam delivery table. Include the wood species and quality options per designation. Generate the 4 mm diagonal edge chamfers and use the nominal 40 mm calculation build-up for lamella metadata. Keep the GL24h 120 × 240 mm representative. The separately listed request-only thickness range is outside the verified discrete schedule. [Schneider delivery table and technical data](https://www.schneider-holz.com/en/products/timber/glulam-glued-wood/glulam/)

The `timber-section` command now generates 144 discrete GL24h, GL28h and GL30h designations across 50 Schneider glulam cross-sections. The receipt gives the 450 listed wood species and surface-quality options across those designations. Independent IFC readback at 100 and 6500 mm verified both cross-section dimensions, four 4 mm diagonal chamfers, both end areas, length and closed topology. The model records the nominal lamella count without modelling individual boards. The 120 × 240 × 2400 mm representative keeps its IFC and preview bytes. [Schneider delivery table and technical data](https://www.schneider-holz.com/en/products/timber/glulam-glued-wood/glulam/)

### Item 4.5 continuation. EN 14374 parallel-veneer LVL beams

Generate the 86 distinct Kerto S-beam cross-sections from the 71 Eurofins certificate sections and the 36 Metsä Wood common sizes. The sources share 21 sections. The unsanded beam uses one square-ended IFC solid, with nominal 3 mm parallel-veneer count, LVL 48 P and separate EN 14374 and industry thickness deviations in the receipt. The cut length accepts up to 25,000 mm and flags lengths below 2,000 mm as request sizes in the datasheet. Sculta IFC readback at 100, 2,000 and 25,000 mm covered all 86 sections, totalling 258 checks. Retain one 45 × 300 × 2400 mm representative. [EN 14374:2004](https://www.dinmedia.de/en/standard/din-en-14374/70543196), [Eurofins certificate Tables 2–4](https://www.metsagroup.com/contentassets/f8ff384a208d4786959efa4bca9fab2c/eurofins_product_certificate_kerto_lvl_s-beam_q-panel.pdf#page=4), [Metsä Wood common-size table](https://www.metsagroup.com/metsawood/products-and-services/products/kerto-lvl/s-beam/), [Metsä Wood datasheet](https://www.metsagroup.com/contentassets/e39dfa793cc343918376a4166feda0c4/kerto-lvl-s-beam-product-datasheet-en.pdf#page=2)

### Item 4.5 continuation. EN 1092-1 Type 01 steel plate flanges

Use the Type 01 matrix in Table 7(a), Figure 4, Table 8 and the pressure-class tables for all 175 listed DN/PN combinations. Follow the matrix cross-references where smaller classes share dimensions. Require a caller-specified bore for the 25 sizes assigned to the purchaser. Generate flat A and raised B1/B2 facings and the documented alternate four-hole pattern where available. The B raised face and selected transition chamfer fit within the overall tabulated thickness. CAD uses a smooth face and records the applicable machining range. Sculta IFC readback passed 357 cases including DN 2000, all flat and raised variants, alternate hole counts and bore limits. Retain one DN100 PN16 B1 draft. [EN 1092-1:2018](https://www.dinmedia.de/en/standard/din-en-1092-1/276418798), [Type and size matrix](https://cnkpipefitting.com/wp-content/uploads/2025/02/BS-EN-1092-1-2018-flanges.pdf#page=30), [Facing figures](https://cnkpipefitting.com/wp-content/uploads/2025/02/BS-EN-1092-1-2018-flanges.pdf#page=36), [Facing dimensions](https://cnkpipefitting.com/wp-content/uploads/2025/02/BS-EN-1092-1-2018-flanges.pdf#page=38)

### Item 4.5 continuation. EN 1092-1 Type 05 steel blind flanges

Use Table 7(g) to select the 218 permitted DN/PN designations and the pressure-class tables for the C4 thickness and bolting pattern, including PN 160–400. Use the specified PN 100 sizes where Table 7(g) directs that substitution for PN 63. Generate the flat A and raised B1/B2 facings with a solid centre and nominal smooth jointing face. Sculta IFC readback passed 441 cases including alternate hole counts, the range through DN 2000, and the PN 400 endpoints. The shared geometry code reproduced the Type 01 geometry scripts exactly across 350 flat and raised cases. Keep one DN100 PN16 B1 blind flange draft. [EN 1092-1:2018](https://www.dinmedia.de/en/standard/din-en-1092-1/276418798), [Blind-flange matrix](https://cnkpipefitting.com/wp-content/uploads/2025/02/BS-EN-1092-1-2018-flanges.pdf#page=32), [Facing figures](https://cnkpipefitting.com/wp-content/uploads/2025/02/BS-EN-1092-1-2018-flanges.pdf#page=36), [Facing dimensions](https://cnkpipefitting.com/wp-content/uploads/2025/02/BS-EN-1092-1-2018-flanges.pdf#page=38)

### Item 4.5 continuation. KLINGER IBC flat gaskets

Generate all 200 DN/PN combinations in the EN 1514-1 columns of KLINGER Information 70.1.1. The schedule predates EN 1514-1:2024. The recipe preserves the cast-iron flange restriction for DN 60 and DN 1500 and accepts a positive free thickness. Optional C-4400 and C-4430 material codes record whether the supplied thickness matches a listed sheet size. Sculta IFC readback passed 403 thickness, material and geometry checks. Keep one DN100 PN16 × 2 mm C-4430 draft. [KLINGER dimensional schedule](https://www.klinger.de/de/technischer-service/downloads?file=files%2FKLINGER-DE%2Fdownloads%2Fprodukte%2Ftechnischer-support%2FKLINGER_INFO_70.1.1.pdf), [EN 1514-1:2024](https://www.dinmedia.de/de/norm/din-en-1514-1/382417441)

### Item 4.5 continuation. EN 1514-1 full-face flat gaskets

Generate 159 DN/PN combinations from the Garlock Form FF schedule for PN 10, 16, 25 and 40 and the KWO schedule for PN 2.5 and 6. Both schedules predate EN 1514-1:2024. The KWO lower-pressure DN 80 rows document their 92 mm bore and the historical EN value of 89 mm. The generator accepts a positive free thickness and uses the listed cylindrical bolt holes on the pitch circle, with up to 48 holes. Sculta IFC readback passed 318 cases at 0.5 and 3 mm and reproduced the 2 mm representative. The shared geometry code reproduced 986 existing plate flange, blind flange and IBC scripts and receipts. Keep one DN100 PN16 × 2 mm representative from the Garlock schedule. [Garlock Form FF table](https://www.garlockeurope.com/wp-content/uploads/Garlock_Catalog_Gasketing_Gasket-Dimensions_20078_EN-EU_LR.pdf#page=7), [KWO Form FF table](https://www.kwo-ptfe.de/downloads/masstabellen/20240205_tbs_dimension_tables_flat_gaskets_din_en_1514_rev.002.pdf#page=3)

### Item 4.5 continuation. EN 1514-1:1997 tongue-and-groove flat gaskets

Use the Garlock Form TG inside and outside diameters, cross-checked against the KWO schedule, for all 92 DN/PN combinations in the 1997 edition. PN 10, 16 and 25 reach DN 1000 and PN 40 reaches DN 600. Record the C/D flange facings and generate the annulus at a caller-selected positive free thickness. Sculta IFC readback passed 185 checks including both range endpoints and the DN100 PN16 × 2 mm representative. [Garlock Form TG table](https://www.garlockeurope.com/wp-content/uploads/Garlock_Catalog_Gasketing_Gasket-Dimensions_20078_EN-EU_LR.pdf#page=23), [KWO dimensional cross-check](https://www.kwo-ptfe.de/downloads/masstabellen/20240205_tbs_dimension_tables_flat_gaskets_din_en_1514_rev.002.pdf#page=2), [EN 1514-1:1997 Table 1](https://upload.digoodcms.com/465/file_1576070574_Flange-gasket-full-size.pdf#page=10)

### Item 4.5 continuation. EN 1514-1:1997 spigot-and-recess flat gaskets

Use the 24 SR diameter pairs and the Table 1 limits to cover 92 DN/PN designations. Apply the 89 mm DN 80 inside diameter from the historical standard and KWO footnote 2. Record the E/F flange facings and generate the annulus at the selected positive free thickness. Sculta IFC readback passed 185 checks including the DN100 PN16 × 2 mm representative. [KWO Form SR table](https://www.kwo-ptfe.de/downloads/masstabellen/20240205_tbs_dimension_tables_flat_gaskets_din_en_1514_rev.002.pdf#page=2), [EN 1514-1:1997 Table 1](https://upload.digoodcms.com/465/file_1576070574_Flange-gasket-full-size.pdf#page=10)

### Item 4.5 continuation. ASME B16.9 long-radius butt-weld elbows

Use the SI columns of Table 6.1-1 to generate 45° and 90° elbows for all 33 NPS designations from 1/2 to 48. Take nominal wall thickness as input. Use a square end through 3 mm, a 37.5° bevel over 3 mm through 22 mm, and a 37.5° and 10° compound bevel above 22 mm, with a nominal 1.6 mm root face on bevelled ends. Use a circular constant bore and tangent weld-end sections to meet the tabulated center-to-end distance. The model uses nominal weld-end intersections and the geometry for a joint without backing rings. Sculta IFC readback passed 247 cases covering size, angle, bore, both end planes, and square, single and compound weld ends. Keep one NPS 4, 90°, 6.02 mm wall representative. [ASME B16.9-2024](https://www.asme.org/codes-standards/find-codes-standards/b16-9-factory-made-wrought-buttwelding-fittings), [Table 6.1-1](https://semetalgroup.com/wp-content/uploads/ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf#page=19), [ASME B16.25-2022](https://www.asme.org/codes-standards/find-codes-standards/b16-25-buttwelding-ends)

### Item 4.5 continuation. ASME B16.9 short-radius butt-weld elbow sizes

Extend the elbow generator with the 19 NPS 1 through 24 short-radius 90° rows in Table 6.1-4. Use the same wall and weld-end parameters and the shorter center-to-end distance from the table. Sculta IFC readback passed 90 square and bevelled cases. The extension reproduced all 247 long-radius meshes and receipts and uses the existing elbow catalogue representative. [ASME B16.9-2024 Table 6.1-4](https://semetalgroup.com/wp-content/uploads/ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf#page=21)

### Item 4.5 continuation. ASME B16.9 3D-radius butt-weld elbow sizes

Extend the elbow generator with the 32 NPS 3/4 through 48 rows in Table 6.1-6, with a choice of 45° or 90°. Sculta IFC readback passed 136 cases covering both angles, both weld ends and square, single and compound preparations. The extension reproduced all 337 previously checked long-radius and short-radius meshes and receipts. The 3D-radius sizes use the existing elbow catalogue representative. [ASME B16.9-2024 Table 6.1-6](https://semetalgroup.com/wp-content/uploads/ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf#page=23)

### Item 4.5 continuation. ASME B16.9 180° butt-weld returns

Use the 21 long-radius and 19 short-radius NPS rows in Tables 6.1-3 and 6.1-5. Take nominal wall thickness as input. Use a constant bore and a half-ellipse centerline to preserve the independently tabulated center-to-center spacing and back-to-face height. Each end uses the nominal ASME B16.25 preparation for the selected wall. Sculta IFC readback passed 89 cases covering both series, the two weld ends and the crown. The shared mesh code reproduced all 473 previously checked elbow meshes and receipts. Keep one NPS 4 long-radius return with 6.02 mm wall. [ASME B16.9-2024 Table 6.1-3](https://semetalgroup.com/wp-content/uploads/ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf#page=21), [Table 6.1-5](https://semetalgroup.com/wp-content/uploads/ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf#page=22)

### Item 4.5 continuation. ASME B16.9 straight butt-weld tees

Use the 33 NPS rows in Table 6.1-7, preserving the independent run and outlet center-to-end dimensions. NPS 26 and larger accept an outlet length override under Note 1. Generate a constant nominal bore with an intersecting cylindrical junction, and apply the square, single or compound weld preparation for the specified wall at all three ports. Sculta IFC readback passed 104 cases including two outlet overrides, the thin-wall thresholds and the NPS 4 representative with 6.02 mm wall. [ASME B16.9-2024 Table 6.1-7](https://semetalgroup.com/wp-content/uploads/ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf#page=24)

### Item 4.5 continuation. ASME B16.9 straight butt-weld crosses

Use the 21 straight-cross designations in Table 6.1-7 and Note 2, from NPS 1/2 through 24. Generate the four ports with the tabulated run and outlet center-to-end distances and the nominal weld preparation for the selected wall. Sculta IFC readback passed 67 cases. The shared geometry code reproduced all 104 straight tee scripts and receipts. Keep one NPS 4 cross with 6.02 mm wall. [ASME B16.9-2024 Table 6.1-7](https://semetalgroup.com/wp-content/uploads/ASME-B16.9-2024-Buttwelding-Fittings-Standard.pdf#page=24)

### Item 4.5 continuation. ASME B16.9 reducing outlet tees

Extend the tee generator with the 213 run and outlet pairs in Table 6.1-8. Use the tabulated run and outlet diameters and independent center-to-end distances. Note 1 permits a caller-selected outlet length for run sizes NPS 14 and larger. Accept independent run and outlet wall thicknesses and apply their nominal ASME B16.25 weld preparations. Sculta IFC readback passed 431 checks across all pairs, mixed weld ends and custom outlet lengths. The exporter retries degenerate junction tessellations with an angular offset while preserving the nominal port dimensions. The extension reproduced all 171 straight tee and cross scripts and receipts. Use the straight tee as the catalogue representative for the tee generator. [ASME B16.9-2024 Table 6.1-8](https://www.gxpipetech.com/uploads/file/20250724/piping-solutions-asme-b16.9-2024-factory-made-wrought-buttwelding-fittings.pdf#page=25), [Table note](https://www.gxpipetech.com/uploads/file/20250724/piping-solutions-asme-b16.9-2024-factory-made-wrought-buttwelding-fittings.pdf#page=30)

### Item 4.5 continuation. ASME B16.9 concentric and eccentric butt-weld reducers

Use the 133 listed nominal pipe size pairs in Table 6.1-11 and offer both concentric and eccentric conical geometry. The eccentric form has a flat side on +X and offsets the small-end axis by the difference in outside radii. Apply the nominal weld preparation independently to each end. Use the printed 355.4 mm small-end outside diameter for the 22 × 14 size. Sculta IFC readback passed 538 checks across both alignments, independent end walls and all tabulated size pairs. Shared mesh code reproduced 562 elbow and return meshes and receipts. Keep one NPS 6 × 4 concentric representative with 7.11 mm and 6.02 mm large-end and small-end walls. [ASME B16.9-2024 Table 6.1-11](https://www.gxpipetech.com/uploads/file/20250724/piping-solutions-asme-b16.9-2024-factory-made-wrought-buttwelding-fittings.pdf#page=34), [Dimensional continuation and conical geometry note](https://www.gxpipetech.com/uploads/file/20250724/piping-solutions-asme-b16.9-2024-factory-made-wrought-buttwelding-fittings.pdf#page=35)

### Item 4.5 continuation. ASME B16.9 ellipsoidal butt-weld caps

Use the 33 NPS rows in Table 6.1-10 and select the length column at the listed wall-thickness limit. For NPS 26 and larger above the listed limit, use a caller-supplied agreed length. Generate the 2:1 ellipsoidal inner crown with a nominal normal wall offset, a straight skirt and the matching square or bevelled weld end. Sculta IFC readback passed 104 checks covering both length columns, agreed lengths, the crown and the weld end. Keep one NPS 4 cap with 6.02 mm wall and a 64 mm length. [ASME B16.9-2024 Table 6.1-10 and length selection notes](https://www.gxpipetech.com/uploads/file/20250724/piping-solutions-asme-b16.9-2024-factory-made-wrought-buttwelding-fittings.pdf#page=32), [ASME BPVC VIII.1 UG-32 ellipsoidal profile](https://www.chinajorson.cn/indexfile/upload_37ccfa9f20f0d461721b7b175515ed8a.pdf#page=105)

### Item 4.5 continuation. KLH cross-laminated timber panels

Use the 45 standard TT and TL layups from KLH's panel schedule and the 16,500 × 3,500 mm envelope in ETA-06/0138. Keep each physical ply in a doubled group and give both plies the group's grain direction. Generate the caller's rectangular cut size as either a single envelope or one solid per ply, with the layer schedule in both receipts. Sculta IFC readback passed 181 cases covering both representations and the cut-size limits. Keep one 2400 × 1200 × 200 mm 7ss TL panel with seven physical plies. [KLH layup schedule](https://www.klh.at/wp-content/uploads/2026/09/klh-structural-pre-analysis-tables.pdf#page=5), [ETA-06/0138 data](https://www.klhuk.com/wp-content/uploads/2019/10/klh-eta-en.pdf#page=13), [EN 16351 context](https://www.dinmedia.de/en/standard/din-en-16351/388285455)

### Item 4.5 continuation. Metsä Kerto LVL Q-panels

Use the 13 published veneer layups including both 21 mm variants. Mark the 111 catalogue and certificate thickness-width pairs while accepting cut dimensions within the published envelope. Widths through 1830 mm accept lengths up to 25,000 mm and wider panels accept lengths up to 20,000 mm. The receipt flags short and narrow pieces available by request. Sculta IFC readback passed 177 cases and the shared geometry code reproduced 181 KLH CLT scripts and receipts. Keep one 2000 × 900 × 39 mm unsanded Q-panel with 13 physical veneers. [Metsä Q-panel datasheet](https://www.metsagroup.com/contentassets/f8ff384a208d4786959efa4bca9fab2c/kerto-lvl-q-panel-product-datasheet-en.pdf#page=2), [Eurofins certificate and width table](https://www.metsagroup.com/contentassets/f8ff384a208d4786959efa4bca9fab2c/eurofins_product_certificate_kerto_lvl_s-beam_q-panel.pdf#page=4), [Metsä common sizes](https://www.metsagroup.com/metsawood/products-and-services/products/kerto-lvl/q-panel/)

### Item 4.6 continuation. BS 4483 welded reinforcement fabric

Use the 15 preferred stock designations in the CARES BS 4483:2025 table. Preserve both wire diameters, both pitches and the four end overhangs in the 4800 × 2400 mm stock sheets. Accept cut panels within the sheet with whole wire pitches and caller-selected overhangs where specified. Model smooth round wires tangent at the weld locations. Sculta IFC readback passed 45 stock, shortened and asymmetric layouts. Keep one B785 stock sheet with 24 longitudinal and 24 transverse wires. [BS 4483:2025](https://knowledge.bsigroup.com/products/steel-fabric-for-the-reinforcement-of-concrete-specification-1), [CARES Figure 1 and Table 1](https://www.carescertification.com/content/HtmlContent/8f1c1746-f707-4485-882f-b6ffd23de879/fdbcfe35-7065-4ef6-ad61-dc2863c48504/Part%207%20%E2%80%93%20Welded%20reinforcement%20fabric%28mesh%29.pdf#page=3)

### Item 5 continuation. Glulam catalogue verification

The staged catalogue contains 177 proposals. All 177 representative IFC hashes matched. The combined geometry audit covers 177 representatives and 10602 additional variants. Build, sync, Jekyll site generation, matching SQLite and DuckDB results for all 177 proposals, routes and raw links passed. The site output contains zero copied CAD, image or database assets.

### Item 4.4 continuation. Expand single-row deep-groove ball bearing envelopes

Use SKF's original tables for the 60, 62, 63 and 64 series and their listed small three-digit designations. Generate the ISO 15 mounting envelope from the three principal dimensions. Key the recipes by the basic designation and retain the full catalogue designation as evidence where a suffix is present. Retain the 6204 draft entry. Verify both end planes, the bore and the outside diameter. [ISO 15:2017](https://www.iso.org/standard/69977.html), [SKF bearing dimension tables](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=42)

Sculta produced closed IFC mounting envelopes for all 145 listed basic designations. Independent readback verified the three mounting dimensions, annular end faces and bore on both ends. The 6204 draft retains its existing IFC and preview, and its command now reads the tracked recipe. Receipts include SKF's full tabulated designation. [SKF single-row deep-groove tables](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=42)

### Item 4.4 continuation. Expand SKF single-row angular-contact ball bearing mounting envelopes

Use the single-row 72 and 73 series tables, preserving each tabulated designation and the ISO 15 bore, outside diameter and width. Keep the existing 7205 BEP representative, whose 25 × 52 × 15 mm mounting dimensions match the 7205 BE table row. Sculta exported 74 closed geometry variants. IFC readback verified all three dimensions, the two end faces and the bore, and confirmed the 7205 mesh matches the retained representative exactly. [SKF 72 series table](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=71), [SKF 73 series table](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=72), [SKF 7205 BEP table](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf#page=410)

### Item 4.4 continuation. Expand SKF single-row cylindrical roller bearing mounting envelopes

The standard and Explorer tables share mounting dimensions across multiple flange and cage arrangements. Use the tabulated numerical designation to generate the common bore, outside diameter and width and record the displayed suffixes as source evidence. Sculta produced 223 closed variant envelopes. IFC readback verified all three dimensions, the two end faces and the bore. The existing NU 206 ECP draft uses the 206 mounting geometry and retains its exact IFC and preview. [ISO 15:2017](https://www.iso.org/standard/69977.html), [SKF cylindrical roller bearing tables](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=138)

### Item 4.4 continuation. Expand SKF NA needle roller bearing mounting envelopes

Use the original SKF NA 48, NA 49 and NA 69 tables for bearings with machined inner rings. Include the listed RS and 2RS options because their mounting widths may change. The existing NA 4904 draft remains the representative. Sculta exported 83 designations, including 14 sealed options. IFC readback verified closed geometry, bore, outside diameter, width and both annular end faces. The unsealed NA 4904 retained its exact mesh, IFC and preview bytes. The dimensional evidence comes from SKF's 2018 tables for the ISO 1206 family. [ISO 1206:2023](https://www.iso.org/standard/85375.html), [SKF NA needle roller bearing tables](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=212)

### Item 4.4 continuation. Expand SKF single-direction thrust ball bearing mounting envelopes

Use SKF's 511, 512, 513 and 514 series tables for the single-direction bearings with flat back faces. The annular envelope uses the shaft-side bore, maximum outside diameter and stack height. Merge cage designations that have the same tabulated dimensions. Sculta generated 128 closed IFC variants. Readback verified the three dimensions, the two end faces and bore. The 51104 representative retains its existing IFC and preview bytes. [ISO 104:2015](https://www.iso.org/standard/62974.html), [SKF thrust ball bearing tables](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=114)

### Item 4.4 continuation. Expand SKF metric single-row tapered roller bearing mounting envelopes

Use the global SKF catalogue table 8.1 for bores, outside diameters, overall widths T and the published ISO dimension series. Cross-check the printed bore against the designation. The North American 2018 edition page 238 mispairs a block of 322 series designations with 302 series dimensions. The global table gives 32220 as 100 × 180 × 49 mm, and the recipe uses that value. The recipe covers the global table's metric ISO-designated models. The inch-series cone/cup entries and separate assemblies require their own datasets. Sculta generated 293 variants and readback verified all three dimensions, the two end faces, the bore and closure. The existing 30205 J2/Q retains its IFC and preview bytes. [ISO 355:2019](https://www.iso.org/standard/73836.html), [SKF global catalogue table 8.1](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf#page=696), [SKF 32220 global table](https://cdn.skfmediahub.skf.com/api/public/0901d196802809de/pdf_preview_medium/0901d196802809de_pdf_preview_medium.pdf#page=708), [SKF 2018 table](https://www.skf.com/binaries/pub12/Images/0901d196807026e8-100-700_SKF_bearings_and_mounted_products_2018_tcm_12-314117.pdf#page=238)

### Item 4.4 continuation. Expand SKF plain and flanged PTFE composite wrapped bushes

Use the SKF 6110 EN metric PTFE tables for the PCM E, special PCM E/VB055 and PCMF E installed envelopes. Take fractional outside diameters of the VB055 designs from the table. Include flange diameter and thickness for PCMF. Sculta generated 159 plain and 35 flanged IFC variants. Readback verified the dimensions, bore, both end faces, flange shoulder where present and closed topology. Each of the two existing forms retains its IFC and preview bytes. [ISO 3547-1:2018](https://www.iso.org/standard/70443.html), [SKF plain PTFE bushing table](https://cdn.skfmediahub.skf.com/api/public/0901d19680229dfc/pdf_preview_medium/0901d19680229dfc_pdf_preview_medium.pdf#page=28), [SKF flanged PTFE bushing table](https://cdn.skfmediahub.skf.com/api/public/0901d19680229dfc/pdf_preview_medium/0901d19680229dfc_pdf_preview_medium.pdf#page=42)

### Item 4.4 continuation. Expand Schaeffler LR NPPU crowned yoke track rollers

Use the manufacturer metric columns and R500 cross-sections for the LR2, LR5 and LR6 NPPU rows. Six inch entries in the bore and width columns read 0.474 in where the manufacturer metric column reads 12 mm. The millimetre geometry uses 12 mm as tabulated. Sculta generated 49 closed IFC variants. Readback verified the bore, maximum diameter, overall width, both end faces and the crown at 25 axial stations. The existing LR203NPPU representative retained its exact IFC and preview bytes. [Schaeffler LR5 tables](https://www.schaeffler.com/remotemedien/media/_shared_media/08_media_library/01_publications/schaeffler_2/catalogue_1/downloads_6/prg_us_us.pdf#page=80), [Schaeffler LR2 and LR6 table](https://www.schaeffler.com/remotemedien/media/_shared_media/08_media_library/01_publications/schaeffler_2/catalogue_1/downloads_6/prg_us_us.pdf#page=84)

### Item 4.4 continuation. Expand THK LM closed linear ball bushing mounting envelopes

Use THK drawing 515-1E for the closed sleeves, with L1 as the outside groove span, L2 as groove width and D0 as groove diameter. Model the LM3 and LM4 as plain closed sleeves because their drawing has no retention groove dimensions. Model two grooves for 15 remaining size rows and use the UU sealed designation for their envelopes. Sculta generated 17 IFC variants. Readback verified the three mounting dimensions, bore, both end faces, every specified groove shoulder and closed topology. LM20UU retained its existing IFC and preview bytes. [THK closed Model LM dimensions and drawing](https://tech.thk.com/en/products/pdfs/en_a04_042.pdf#page=1), [ISO 10285:2007](https://www.iso.org/standard/32465.html)

### Item 4.4 continuation. Expand SKF and Ewellix open linear ball bushing recipes

Track the seven SKF LBCF A mounting envelopes using the SKF catalogue bore, outside diameter, length, C3 inner groove span and open-sector dimensions. The SKF design uses selected 1.5 mm groove widths and 0.65 mm radial groove depths. Preserve the existing SKF LBCF 20 A representative and link its regeneration command to the tracked recipe. [SKF LBCF A engineering catalogue](https://assets.rs-online.com/v1700505195/Datasheets/3568267ce04b93d04753b92fa98656e2.pdf#page=28)

Generate the six Ewellix D size designations and the 50 A designation shown in the later LBCF table. Use the tabulated C1 outer groove span and minimum groove width, and select the nominal root diameter from the shaft retaining-ring installation table referenced by Ewellix. REYHER lists Ø47 mm as an intermediate size with a 44.5 mm groove root. The Ewellix edition identifies the size 40 D as under development in its designation table. Sculta generated seven closed IFC variants. Readback verified the three mounting dimensions, retaining groove dimensions, open-sector faces and bore chord. Regeneration of the original SKF representative produced the same mesh. [Ewellix LBCF engineering catalogue](https://www.albeco.com.pl/pl/katalog/preview/Ewellix_linear_bearings_units_and_shafts_catalogue.pdf#page=92), [Ewellix axial location instructions](https://www.albeco.com.pl/pl/katalog/preview/Ewellix_linear_bearings_units_and_shafts_catalogue.pdf#page=156), [REYHER retaining-ring and groove table](https://www.reyher.de/fileadmin/user_upload/Downloadbereich/REYHER_Katalog_2020_04_Deutsch_Web_ks.pdf#page=798)

### Item 4.4 continuation. Expand SAMICK LMF round-flange linear ball bushing mounting envelopes

Use SAMICK 2402E for all 15 LMF UU designations in the standard-length round-flange table, including the short LMF08SUU. The source drawing shows four counterbored mounting holes. Sculta IFC readback verified all four holes and their counterbore shoulders, the bolt circle, flange thickness, sleeve diameter, working bore, overall length and closed topology for all 15 sizes. The LMF20UU representative retained its exact IFC and preview bytes. [SAMICK 2402E LMF drawing](https://www.bearing.co.il/wp-content/uploads/2025/02/SAMICK-Linear-Bushing-Linear-Motion-System.pdf#page=76), [SAMICK LMF dimension table](https://www.bearing.co.il/wp-content/uploads/2025/02/SAMICK-Linear-Bushing-Linear-Motion-System.pdf#page=77)

### Item 4.4 continuation. Expand HIWIN HGR R top-mounted guide rail envelopes

Use the eight HGR R rows in GW-05-8-EN-2505-MA section 12.4.1. Preserve that revision's minimum lengths, symmetric end limits and standard or request-only maximum lengths. For a requested length, choose the largest hole count allowed by minimum end distance and verify the resulting symmetric margins. Receipts flag request-only lengths and record the HIWIN mounting bolt and rail mass. The generator uses a rectangular section with the sourced mounting holes and counterbores. The download returned HTTP 404. The publisher's indexed page supplied the revision-specific length limits, and the global HG catalogue corroborates the section and hole dimensions. [HIWIN GW-05-8-EN-2505-MA section 12.4.1](https://www.hiwin.de/medias/sys_master/hiwinDocumentMedia/h9e/h99/14745346342942/HIWIN%20ASSEMBLY%20INSTRUCTIONS%20LINEAR%20GUIDEWAY/HIWIN-ASSEMBLY-INSTRUCTIONS-LINEAR-GUIDEWAY.PDF?attachment=true#page=90), [HIWIN HG section and mounting dimensions](https://hiwin.com/wp-content/uploads/2026/08/HIWIN-Linear-Guideway-Catalog-1.pdf#page=45)

Sculta generated 39 IFC samples at minimum length, either side of the next hole-pattern transition, the standard maximum and the request-only maximum where listed. IFC readback verified the envelope, hole positions, shoulders and closure. The largest measured radius deviation was 0.00471 mm on the HGR65R counterbores. The 180 mm HGR15R retains its IFC and preview bytes.

### Item 4.4 continuation. Expand HIWIN HGW and QHW four-hole flanged guide block envelopes

Use HIWIN Table 3.8 to generate the listed CC and HC blocks sharing HGR rail envelopes. Include the two HGW30 SE overall lengths marked in the source. Keep the existing HGW15CC draft as the representative, and use the nominal tap-drill diameters for the smooth mounting cores. Sculta generated 28 IFC block variants. Readback verified the envelope and installed height, the matching rail channel, four mounting positions and core diameters, and closed topology. The HGW15CC representative retained its exact IFC and preview bytes. [HIWIN Table 3.8 block dimensions](https://www.hiwin.de/medias/sys_master/hiwinDocumentMedia/hc6/ha0/14745346572318/HIWIN%20CATALOGUE%20LINEAR%20GUIDEWAYS/HIWIN-CATALOGUE-LINEAR-GUIDEWAYS.PDF?attachment=true#page=42), [HIWIN HG mounting dimensions](https://hiwin.com/wp-content/uploads/2026/08/HIWIN-Linear-Guideway-Catalog-1.pdf#page=45)

### Item 4.4 continuation. Expand SKF GE E and ES unsealed radial spherical plain bearings

Pair SKF's principal dimension and tilt rows with the adjacent dₖ raceway tables. Keep the GE 20 ES representative and generate the discrete unsealed GE E and ES designations. Sculta caps revolutions at 128 segments. The generator sizes the tessellation and selects a radial CAD gap of at least 0.02 mm, increasing it as needed to clear the faceted outer race on larger sizes. The receipts distinguish this selected gap from the nominal SKF raceway diameter. [SKF 6116/1 metric spherical plain bearing tables](https://www.skf.com/binaries/pub12/Images/0901d19680154a05-06116_1-EN_tcm_12-122020.pdf#page=106), [ISO 12240-1:1998](https://www.iso.org/standard/24243.html)

Sculta produced 78 IFC checks across the 26 verified designations at zero and both catalogue tilt limits. Readback verified the five principal dimensions, the specified inner-ring tilt, two individually closed rings and a conservative positive mesh separation. The smallest measured separation was 0.00523 mm. The existing GE 20 ES IFC and preview bytes were retained.

### Item 4.4 continuation. Expand SKF SI and SIA female spherical rod ends

Use the paired SKF 6116/1 steel-on-steel tables for the right-hand SI/SIA and left-hand SIL/SILA models. The recipe uses the working bore, eye diameter and width, inner ring width, raceway diameter, centre height, minimum thread length, attachment diameter, thread pitch, wrench flats and tilt limits. Use a single loft from the eye transition to the female shank end to avoid degenerate triangles from the intersecting shank solids. The model includes a smooth blind thread envelope, with handedness in the receipt. The eye-to-shank transition is a simplified CAD loft. [SKF 6116/1 female rod end dimensions](https://www.skf.com/binaries/pub12/Images/0901d19680154a05-06116_1-EN_tcm_12-122020.pdf#page=174), [ISO 12240-4:1998](https://www.iso.org/standard/24246.html), [ISO 261:1998](https://www.iso.org/standard/4165.html)

Sculta produced 88 checks covering the 44 catalogue designations at zero tilt and both limits for the right-hand geometry. IFC readback verified closed housing and ring geometry, the working bore and raceway, the blind thread depth, wrench flats and positive clearance. The SI 20 ES draft uses the revised IFC and isometric preview with the same mounting dimensions and tilt as before.

### Item 4.4 continuation. Expand SKF SA and SAA male spherical rod ends

Use the paired SKF 6116/1 steel-on-steel tables for the right-hand SA/SAA and left-hand SAL/SALA models. Generate the working bore, spherical eye, inner ring, installed centre height, selected neck transition and the shaft attachment at the nominal pitch diameter for the catalogue minimum thread length. The receipt gives the thread pitch and hand. [SKF 6116/1 male rod end dimensions](https://www.skf.com/binaries/pub12/Images/0901d19680154a05-06116_1-EN_tcm_12-122020.pdf#page=180), [ISO 12240-4:1998](https://www.iso.org/standard/24246.html), [ISO 261:1998](https://www.iso.org/standard/4165.html)

Sculta produced 88 checks covering the 44 catalogue designations at zero tilt and both limits for the right-hand geometry. Independent IFC readback verified closed housing and ring geometry, the working bore and raceway diameter, shaft thread region and shoulder, overall centre height and positive separation between the two parts. The SA 20 ES representative retained its IFC and preview bytes.

### Item 4.4 continuation. Expand ISO 3290-1 nominal steel bearing balls

Use the 78 preferred nominal diameters from the two reviewed Table 1 pages, covering 0.3 to 18.25625 mm. Use the printed metric value for CAD and retain the fractional inch designation in the receipt where listed. Gauges and grades describe manufacturing variation around size and remain outside the nominal tessellated geometry. The continuation of Table 1 needs a verified copy to extend the series above 18.25625 mm. [ISO 3290-1:2014](https://www.iso.org/standard/60132.html), [Table 1 first page](https://cdn.standards.iteh.ai/samples/60132/248fd42d341f491887f5f3062de3ea0b/ISO-3290-1-2014.pdf#page=10), [Table 1 second page](https://cdn.standards.iteh.ai/samples/60132/248fd42d341f491887f5f3062de3ea0b/ISO-3290-1-2014.pdf#page=11)

Sculta produced closed IFC balls for all 78 verified diameters. Readback checked centred bounds on all axes, the nominal radii at mesh vertices and the expected tessellated volume. The 6.35 mm catalogue representative retains its IFC and preview bytes.

### Item 4.4 continuation. Expand ISO 3096 rounded-end needle rollers

Generate all 112 preferred diameter and length pairs from Table 2, across 11 diameters. Use the rounded-end form in Figure 2 and select hemispherical ends. Match each supported length to its diameter from the table. [ISO 3096:2018](https://www.iso.org/standard/67519.html), [ISO 3096 Figure 2 and Table 2](https://preview.sist.si/sist-preview/67519/8ef4abfef2164853b643007d89adb482/ISO-3096-2018.pdf#page=10)

Sculta produced all 112 IFC variants. Independent readback verified closed geometry, overall length, cylinder diameter and the selected curvature and junction planes of both ends. The Ø3 × 13.8 mm representative retained its IFC and preview bytes.

### Item 4.4 continuation. Expand ISO 12297-1 straight-profile cylindrical steel rollers

Use the nine diameter and length pairs from the reviewed first page of Table 1, spanning 3 to 4.5 mm diameter. Select circular end corners inside the pair's tabulated radial and axial limits. The `--corner-radius-mm` argument accepts other values in that range and rejects values outside it before generating geometry. Coverage beyond the nine reviewed rows requires evidence from the continuation of Table 1. [ISO 12297-1:2021](https://www.iso.org/standard/76434.html), [ISO 12297-1 Figure 1b and Table 1 preview](https://cdn.standards.iteh.ai/samples/76434/7d5bbd61c74143edb988017c82a500eb/ISO-12297-1-2021.pdf#page=11)

Readback verified 28 closed IFC variants at default, minimum, maximum and one custom radius. Each check covered diameter, length, both curved transitions and flat end faces. The Ø4 × 6 mm representative retained its IFC and preview bytes.

### Item 4.5 continuation. Expand Alufab metric square four-slot fit profiles

Track TS20-20M and TS40-40M. Use the manufacturer section sizes, slot openings and pockets, pocket depths, bore sizes and maximum stock lengths. The recipes select lip, shoulder and pocket floor widths where the manufacturer drawing leaves them unspecified. Extrude the closed outline and bore directly to preserve the cross-section at long lengths. Sculta IFC readback at 1, 160 and 6000 mm verified both sections, all four slot interfaces, core bore, end areas and closed topology. Both calculated fit areas were within 1% of the catalogue estimates. The existing 160 mm TS20-20M retains its IFC and preview bytes. Regeneration produces the same nominal section with different end-face triangulation. [Alufab TS20-20M drawing](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=2), [Alufab TS40-40M drawing](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=6)

### Item 4.5 continuation. Generate Alufab rectangular six-slot fit profiles

Use the TS20-40M and TS40-80M drawings for rectangular envelope sizes, slot openings and pockets, depths and station spacing, and two core bores. Model the selected central hexagonal cavity between the two core bores. Use one TS20-40M catalogue draft at 160 mm. Sculta IFC readback at 1, 160 and 6000 mm verified both sections, all six slot interfaces, two bores, central cavity, length and closed topology. Both calculated fit areas were within 1% of the catalogue estimates. [Alufab TS20-40M drawing](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=5), [Alufab TS40-80M drawing](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=17)

### Item 4.5 continuation. Generate Alufab square T-slot face patterns

Use the Alufab 20 mm and 40 mm adjacent and opposed two-slot drawings and the 40 mm single-slot drawing. Generate each documented open-face pattern and use selected longitudinal cavities behind the closed faces. Keep the existing square profile as the catalogue representative. Sculta IFC readback at 1, 160 and 6000 mm verified 15 variants, including each open and closed face, the core bore, internal cavities, cut lengths and closed topology. The fit areas were within 1% of the catalogue's estimated values. The previous four-slot and six-slot geometry checks also passed. [Alufab 20 mm adjacent slots](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=3), [Alufab 20 mm opposed slots](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=4), [Alufab 40 mm adjacent and opposed slots](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=9), [Alufab 40 mm mono-slot](https://www.alufabinc.com/wp-content/uploads/2019/03/Metric-Extrusion-catalog.pdf#page=11)

### Item 4.5 continuation. Generate TH 35 steel mounting rails

Use the Phoenix Contact cross-sections for the TH 35-7.5 and TH 35-15 mounting interfaces, including the 1.5 mm wall and tapered lips of the selected deep variant. Use the manufacturer drawings for eight mounting-slot schedules. Generate unperforated rails and cuts up to 2000 mm with complete slots, centred by default or registered to a caller-supplied first slot centre. [IEC 60715:2017](https://webstore.iec.ch/en/publication/29026), [Phoenix Contact shallow section](https://media.digikey.com/pdf/Data%20Sheets/Phoenix%20Contact%20PDFs/1207649.pdf#page=2), [Phoenix Contact deep section](https://assets.rs-online.com/image/upload/v1698865812/Datasheets/4d300ea97e4b178f2d26c899c87038cc.pdf#page=2), [Weidmüller slot schedules](https://assets.dam.weidmueller.com/assets/api/eb7c830c-bf83-4f0d-ac3c-53c328a85fa9/Original/MB_KC_DIN-RAILS_AND_ELECTRICAL_BUSBARS_EN_Web.pdf#page=17)

Sculta IFC readback verified 29 lengths and slot configurations. Checks covered the fit envelope, bend radii, lips, holes, volume and closed topology. Submit the IFC and regeneration command as an improvement to the existing Phoenix Contact 0807012 100 mm cut. The staging build verifies the IFC as the primary file because the catalogue supports one CAD file per record. The published record retains its DWG pending review.

### Item 4.5 continuation. Generate IEC 60715 C-section mounting rails

Use Annex A.5 for C 20, C 30, C 40 and C 50. Select the tabulated maximum inside radius for the nominal rolled bends. Generate plain lips on C 20 and C 30 and returned lips on C 40 and C 50. Use 2000 mm as the generator's cut length limit. [IEC 60715:2017](https://webstore.iec.ch/en/publication/29026), [Annex A.5 and Table A.1](https://standards.iteh.ai/catalog/standards/iec/66c24f6d-156e-4675-b211-a5a11d354792/iec-60715-2017), [Figure A.7 in the national adoption](https://meganorm.ru/mega_doc/norm/gost_gosudarstvennyj-standart/13/gost_IEC_60715-2021_mezhgosudarstvennyy_standart_apparatura_/meganorm_210683.png)

Sculta IFC readback verified all four sections at 0.5, 160 and 2000 mm. Checks covered the outside dimensions, opening, lips, wall and bend radii, enclosed volume and closed mesh. Stage one 160 mm C 40 draft for the family.

### Item 4.5 continuation. Generate IEC 60715 G 32 mounting rails

Use Annex A.6 for the asymmetric 32 × 15 mm profile with 1.5 mm steel wall, 2 mm inside bend radii, 16.5 mm opening and a 6 mm depth step between the lips. Generate blank cuts up to 2000 mm and complete 15 × 6.2 mm slots on 25 mm pitch using the Phoenix Contact 1201002 schedule. [IEC 60715:2017](https://webstore.iec.ch/en/publication/29026), [Figure A.9 in the national adoption](https://meganorm.ru/mega_doc/norm/gost_gosudarstvennyj-standart/13/gost_IEC_60715-2021_mezhgosudarstvennyy_standart_apparatura_/meganorm_295553.png), [Phoenix Contact slot drawing](https://www.mouser.com/datasheet/3/507/10/phoenix_contact_1201002_en.pdf#page=2)

Sculta IFC readback verified six blank and slotted configurations. Checks covered the full cross-section, lip stations, volume, closed topology and slot pitch and offsets. Stage one 100 mm perforated rail with four slots.

### Item 4.5 continuation. Extend the top-hat mounting-rail recipe with IEC Annex A profiles

Generate TH 15-5.5 with the selected R0.2 web and R0.5 lip bends, TH 35-15 with a 24 mm body, a 2.3 mm wall and a continuous 15° lip taper, and TH 75-25 with a 50 mm body and 3 mm wall. Use the Weidmüller 12 × 4.2 mm slot pattern at 20 mm pitch on TH 15-5.5 and offer blank cuts for all three. [IEC 60715:2017](https://webstore.iec.ch/en/publication/29026), [Figure A.1](https://meganorm.ru/mega_doc/norm/gost_gosudarstvennyj-standart/13/gost_IEC_60715-2021_mezhgosudarstvennyy_standart_apparatura_/meganorm_406610.png), [Figure A.3](https://meganorm.ru/mega_doc/norm/gost_gosudarstvennyj-standart/13/gost_IEC_60715-2021_mezhgosudarstvennyy_standart_apparatura_/meganorm_637996.png), [Figure A.5](https://meganorm.ru/mega_doc/norm/gost_gosudarstvennyj-standart/13/gost_IEC_60715-2021_mezhgosudarstvennyy_standart_apparatura_/meganorm_460173.png), [Phoenix Contact 1201798 drawing](https://datasheet.ersaelectronics.com/static/datasheets/phoenix-contact/phoenix-contact-1201798.pdf#page=3), [Weidmüller TH 15 slot drawing](https://assets.dam.weidmueller.com/assets/api/eb7c830c-bf83-4f0d-ac3c-53c328a85fa9/Original/MB_KC_DIN-RAILS_AND_ELECTRICAL_BUSBARS_EN_Web.pdf#page=15)

Sculta IFC readback verified 13 configurations. Checks included the distinct paired bend radii, the deep rail lip taper, section area, cut length and closed topology. On the 2 m TH 15-5.5 rail with 100 holes, the largest measured slot-edge vertex deviation from the nominal capsule was 0.007 mm. The existing TH 35-7.5 continues as the representative for the top-hat family.

### Item 4.4 continuation. Generate SKF metric cast pillow-block mounting envelopes

Use the SKF SY and SYJ TF and TR tables for 37 units with 12 to 100 mm shafts. Match each row to its housing and YAR insert. Preserve the footprint, step and shaft heights, mounting slot centres and profiles, shaft bore and insert ends. Use a selected casting outline and 0.05 mm radial clearance between the spherical insert and its seat. Represent each insert as a single fit envelope with the combined ring geometry. Use 73.3 mm for the SYJ 75 TF insert width from the YAR 215-2F table and retain the housing table's 73.1 mm value in the receipt. [SKF 13728 EN housings and units](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=124), [SKF insert dimensions](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=94), [ISO 3228:2013](https://www.iso.org/standard/53719.html), [ISO 9628:2019](https://www.iso.org/standard/74813.html)

Sculta IFC readback verified all 37 assemblies. Checks covered two closed solids per assembly, the housing envelope, the two oblong slots, the shaft axis and bore, the ring envelopes, and the spherical seat clearance. Submit one improvement to the existing C122 SY 25 TF mounting reference. The staging build uses the generated IFC as the primary review file and the published record retains its DWG pending review.

### Item 4.4 continuation. Generate SKF metric cast square-flanged bearing units

Use the FY and FYJ TF and TR tables for 37 units with 12 to 100 mm shafts. Preserve the mounting-face datum, shell and flange axial stations, centred four-bolt pattern, 3.2 mm back-face recess, shaft bore, and locking face. Use the same spherical YAR insert envelopes and 0.05 mm radial seat clearance as the pillow-block generator. Use the YAR 215-2F width of 73.3 mm for FYJ 75 TF and retain the housing table width of 73.1 mm in the receipt. [SKF 13728 EN square flange tables](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=180), [SKF insert tables](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=94), [ISO 3228:2013](https://www.iso.org/standard/53719.html)

Sculta IFC readback verified 37 assemblies with two closed solids each. Checks covered the flange, housing envelope, bolt-hole diameters and centres, mounting recess diameter and depth, shaft bore, insert axial positions and seat clearance. Stage one 25 mm FY 25 TF catalogue draft.

### Item 4.4 continuation. Generate SKF metric cast oval-flanged bearing units

Use the FYTB and FYTJ TF and TR tables for 24 units with 12 to 50 mm shafts. Preserve the oval flange span and width, two mounting holes, 3.2 mm back-face recess, axial stations and insert interface. Use tangent arcs for the selected casting outline and the same spherical seat and ring envelopes as the square flange. [SKF 13728 EN oval flange tables](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=202), [SKF insert tables](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=94)

Sculta IFC readback verified 24 assemblies with two closed solids each. Checks covered the outline, two through-holes, back-face recess, shaft bore, ring envelope and seat clearance. Stage one FYTB 25 TF draft.

### Item 4.4 continuation. Generate SKF metric cast round-flanged bearing units

Use the FYC TF table for ten units with 20 to 65 mm shafts. Preserve the mounting plane, flange and rear pilot diameters, pilot depth, housing end planes and four bolt holes at the tabulated square spacing. Record the nominal bolt-circle diameter and the pilot's h8 tolerance designation. Use the same spherical YAR insert envelopes and seat clearance as the other SKF cast units. [SKF 13728 EN round flange table](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=220), [SKF insert tables](https://cdn.skfmediahub.skf.com/api/public/0901d196802a2b8f/pdf_preview_medium/0901d196802a2b8f_pdf_preview_medium.pdf%20-%20cid-129182#page=94)

Sculta IFC readback verified all ten assemblies with two closed solids each. Checks covered the rear pilot, flange, bolt pattern, shaft bore, insert faces and seat clearance. Stage one FYC 25 TF draft.

### Item 4.5 continuation. Generate ASME B16.11 socket-weld couplings

Use the SI dimensions in Table 6.1-2 for full and half couplings across 27 NPS and class pairs. Use the specified limits for the socket and body bores, socket depth and wall, and the laying length E or F. Verify the body wall against Table 6.1-1. Default to bore tolerance midpoints, the minimum socket depth and average wall, and the nominal laying length. Use square end flats and coaxial bores. [ASME B16.11-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-11-forged-fittings-socket-welding-threaded/2021), [coupling dimensions and sketches](https://www.alekvs.com/wp-content/uploads/2026/03/ASME-B16.11-2021-Forged-Fittings-Socket-Welding-and-Threaded.pdf#page=21)

Sculta IFC readback verified 162 nominal and dimensional-boundary cases. Checks covered the end and shoulder planes, bores, wall, laying length, volume and closed topology. Stage one NPS 1 Class 3000 full coupling.

### Item 4.5 continuation. Generate ASME B16.11 socket-weld caps

Use the SI cap rows in Table 6.1-2, within the class and NPS ranges in Table 1.1.1-1. Retain the socket bore tolerance, minimum insertion depth, and minimum socket and end wall thicknesses. Generate one coaxial blind socket with flat bottom and outside end faces. [ASME B16.11-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-11-forged-fittings-socket-welding-threaded/2021), [cap drawing and dimensions](https://www.alekvs.com/wp-content/uploads/2026/03/ASME-B16.11-2021-Forged-Fittings-Socket-Welding-and-Threaded.pdf#page=21)

Sculta IFC readback verified 81 cases across all 27 supported NPS and class pairs. Checks covered the bore and wall dimensions, blind bottom, minimum end wall, length, volume and closed topology. Stage one NPS 1 Class 3000 cap.

### Item 4.5 continuation. Generate ASME B16.11 equal-end socket-weld elbows

Use the SI 45° and 90° rows in Table 6.1-1 for 27 NPS and class pairs. Preserve the centre-to-bottom dimension and its tolerance, the socket depth and bores, and the body wall. Generate concentric socket collars with a selected circular body bend. Join intersecting outside collars and fill the casting between them at the inside of the bend. [ASME B16.11-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-11-forged-fittings-socket-welding-threaded/2021), [elbow sketches and dimensions](https://www.alekvs.com/wp-content/uploads/2026/03/ASME-B16.11-2021-Forged-Fittings-Socket-Welding-and-Threaded.pdf#page=19)

Sculta IFC readback verified 162 nominal and dimensional-boundary cases. Checks covered both end faces, the two socket bottoms, the bore and wall at the bend, volume and closed topology. Stage one NPS 1 Class 3000 90° elbow.

### Item 4.5 continuation. Generate ASME B16.11 equal-end socket-weld tees

Use the SI tee rows in Table 6.1-1 for 27 NPS and class pairs. Preserve the three socket depths and bores, the common centre-to-bottom dimension and its tolerance, and the body wall. Join the cylindrical body bores and taper the outside of each branch to its collar. [ASME B16.11-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-11-forged-fittings-socket-welding-threaded/2021), [tee sketch and dimensions](https://www.alekvs.com/wp-content/uploads/2026/03/ASME-B16.11-2021-Forged-Fittings-Socket-Welding-and-Threaded.pdf#page=19)

Sculta IFC readback verified 81 nominal and dimensional-boundary cases. Checks covered all three end faces and shoulders, socket and body bores, outside dimensions, volume and closed topology. Stage one NPS 1 Class 3000 tee.

### Item 4.5 continuation. Generate ASME B16.11 equal-end socket-weld crosses

Use the SI cross rows in Table 6.1-1 for 27 NPS and class pairs. Use equal socket and body dimensions on all four arms, perpendicular run axes, the specified centre-to-bottom tolerance and the selected outside collar transition. [ASME B16.11-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-11-forged-fittings-socket-welding-threaded/2021), [cross sketch and dimensions](https://www.alekvs.com/wp-content/uploads/2026/03/ASME-B16.11-2021-Forged-Fittings-Socket-Welding-and-Threaded.pdf#page=19)

Sculta IFC readback verified 81 nominal and dimensional-boundary cases. Checks covered all four sockets, cylindrical bore intersections, body walls, outside dimensions, volume and closed topology. Stage one NPS 1 Class 3000 cross.

### Item 4.5 continuation. Generate EN 14195 MFO CW drywall studs

Use the dimensioned MFO 1S and 1E CW sections in nominal widths 50, 75 and 100 mm. Generate the 48.8, 73.8 and 98.8 mm web envelopes, unequal flange heights, 6 mm return lips and two 1.5 mm web ribs. Accept 0.50 to 0.60 mm sheet and cuts up to 4000 mm. Use selected bend radii and rib ramps with smooth flange surfaces and an unpunched web. [EN 14195:2014](https://landingpage.bsigroup.com/LandingPage/Standard?UPI=000000000030251992), [MFO 1S CW drawings](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=5), [MFO 1E CW drawings](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=7)

Sculta IFC readback verified 55 configurations. Checks covered the flange levels, return lips, rib heights and positions, sheet wall, cut faces, volume and closed topology. Stage one 160 mm cut of MFO 1S C75.

### Item 4.5 continuation. Generate EN 14195 MFO UW drywall tracks

Use the dimensioned MFO 1S and 1E UW sections for 50, 75 and 100 mm widths, with 40 mm standard or 30 mm eco flanges. Generate two 1.5 mm web ribs and preserve the section through arbitrary cuts up to 4000 mm in 0.50 to 0.60 mm sheet. Use smooth flanges, the selected rib toe offset of 6.6 mm and selected bend radii. [EN 14195:2014](https://landingpage.bsigroup.com/LandingPage/Standard?UPI=000000000030251992), [MFO 1S UW drawings](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=6), [MFO 1E UW drawings](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=8)

Sculta IFC readback verified 55 configurations covering width, flange heights, rib geometry, wall, cut length, volume and closed topology. Stage one 160 mm cut of MFO 1S U75.

### Item 4.5 continuation. Generate EN 10162 MFO UA door jambs

Use the MFO UA 50, 75 and 100 cross-sections with 40 mm flanges and 1.80 to 2.00 mm galvanised sheet. Use one central slot row on UA 50 and two rows on 34 mm centres for UA 75 and 100. Place 40 × 8.2 mm slots at 60 mm pitch and allow the caller to register the first complete slot or generate a plain section. Use a selected 2 mm inside bend. [EN 10162:2003](https://knowledge.bsigroup.com/products/cold-rolled-steel-sections-technical-delivery-conditions-dimensional-and-cross-sectional-tolerances), [MFO sections and perforations](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=9)

Sculta IFC readback verified 21 stock and cut configurations, including the 4000 mm two-row profile. Checks covered the section, flange bends, wall, slot positions and dimensions, volume and closed topology. The largest measured slot-edge vertex deviation was 0.004 mm. Stage one 160 mm UA 75 with four slots.

### Item 4.5 continuation. Generate EN 13964 MFO CD 60 ceiling channels

Use the dimensioned 1S CD 60 sheet for the 60 × 27 mm envelope, 45° return lips, 1.3 mm flange ribs at the drawn stations and the longitudinal web ribs. Accept 0.50 to 0.60 mm sheet, 6 to 7 mm lip length measured from the virtual bend, and cuts up to 4000 mm. Select the small rib bend radii and the span of the centre web rib. [EN 13964:2014](https://knowledge.bsigroup.com/products/suspended-ceilings-requirements-and-test-methods), [MFO CD 60 section drawing](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=4)

Sculta IFC readback verified 27 combinations of sheet thickness, lip length and cut length. Checks covered the flange levels and ribs, the web ribs, sheet thickness, volume and closed topology. Tessellation puts the rounded top within 0.002 mm of the nominal height. Stage one 160 mm CD 60 section.

### Item 4.5 continuation. Generate EN 13964 MFO UD ceiling channels

Use the 28.2 mm web of the MFO 1S UD 27 and 1E UD sections. Preserve the 27 mm standard flange and accept eco flange heights from 23 to 25 mm. Use the drawn 9 mm offsets to form the central web band, with a selected 0.6 mm rise and bend radii. Accept 0.50 to 0.60 mm sheet and cuts up to 4000 mm. [EN 13964:2014](https://knowledge.bsigroup.com/products/suspended-ceilings-requirements-and-test-methods), [MFO UD section drawings](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=4)

Sculta IFC readback verified 36 flange, sheet and cut-length configurations, covering the open flange ends, raised band, sheet wall, volume and closed topology. Stage one 160 mm 1S UD 27 section.

### Item 4.5 continuation. Generate EN 14195 MFO drywall hat profiles

Use the 71/48/15 section drawing with 71 mm overall width, 48 mm body width, 15.5 mm height and 3 ± 1 mm flange hems. Default to the 0.50 mm thickness that yields the nominal 47 mm inside opening. Accept 0.50 to 0.60 mm sheet and cuts up to 3000 mm, derived from the package's 300 linear metres per 100 pieces. Use selected bend radii, hem clearance and centre bead geometry. [EN 14195:2014](https://landingpage.bsigroup.com/LandingPage/Standard?UPI=000000000030251992), [MFO hat section drawing](https://www.mfo.pl/sites/default/files/MFO-katalog-G-K_ENG.pdf#page=10)

Sculta IFC readback verified 27 combinations of sheet thickness, hem length and cut length. Checks covered the exact section envelope, web bead, fold width and clearance, cut faces, volume and closed topology. Stage one 160 mm section.

### Item 4.4 continuation. Generate ISO 10243 rectangular-wire die springs

Use the 107 nominal light-rate combinations in Table 2, the guide and housing fits, and the length tolerance from Table 1. Generate a fit envelope at the free or installed height, accepting up to 40% compression for light springs. Accept caller-supplied rectangular wire dimensions, coil diameter and turn count to generate a right-hand, constant-pitch helix with open ends. Carry the standard rate and green class colour in the receipt. [ISO 10243:2019](https://www.iso.org/standard/75679.html), [Tables 1 and 2](https://cdn.standards.iteh.ai/samples/75679/939e0c3f102e462aa1e44a93ce011428/ISO-10243-2019.pdf#page=6)

Sculta IFC readback verified 233 fit-envelope and coil exports. Stage one illustrative 32 mm spring for a 10 mm housing and 5 mm guide with the selected 9.2 mm coil diameter, 1.7 × 1.1 mm wire and eight turns. Keep further sizes and rate classes available as generator inputs.

### Item 4.4 continuation. Extend ISO 10243 die springs to all rate classes

Use the 109 medium, 97 strong and 96 extra-strong designations in Tables 3 through 5. Carry the blue, red and yellow class colours and the respective 37.5%, 30% and 25% maximum deflections in the generator. Use the same fit envelope and caller-supplied coil geometry as for the light class. [ISO 10243:2019](https://www.iso.org/standard/75679.html), [Tables 3 through 5](https://previewnorm.com/iso/ISO%2010243-2019%20PDF.pdf#page=11)

Sculta IFC readback verified 654 exports across the three rate classes, exercising every nominal combination at free height and maximum operating deflection, with free and compressed coil cases for each housing and guide pair. Retain the single existing die-spring catalogue draft.

### Item 4.5 continuation. Generate ASME B16.5 raised-face welding neck flanges

Join the SI flange and drilling tables by NPS and class. Follow the Class 400 and 900 references for the small sizes, and convert the specified inch drill diameters to millimetres. Use Table 4 and Section 6.4 for the raised face. Require the caller to provide a matching pipe bore where the table assigns it to the purchaser. Model a straight bore, tapered hub and the no-backing-ring weld end. Verify the limits of the selected weld-end detail against Figures 7 and 8. Stage a single NPS 4 Class 150 representative and validate bores, collar and weld-end geometry, hole positions, volume and closed topology across the other sizes. [ASME B16.5:2025](https://www.asme.org/codes-standards/find-codes-standards/b16-5-pipe-flanges-flanged-fittings-nps-1-2-nps-24-metric-inch-standard/2025), [Weld-end detail](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=41), [SI facing and drilling tables](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=130)

The generator covers 136 NPS and class combinations, including 106 purchaser-specified bores. It supports the prepared weld end, including a 3 mm blend on compound bevels, and square unprepared stock. Sculta IFC readback verified 274 cases with both options for every designation, a compound-bevel example and the single NPS 4 Class 150 draft. Checks covered the raised face, wall, hub dimensions, hole pattern, volume and closed topology.

### Item 4.5 continuation. Add flat and ring-joint facings to welding neck flanges

Use the flat face at the minimum flange thickness and assign the ring-joint sizes and groove sections from Table 5. Use the ring-joint land diameter, 23° groove sides and the tabulated bottom radii. Shape the raised ring around the bolt bores where their nominal projections intersect. Verify the groove against the available bore and the depth against the flange land. Retain the single weld-neck flange draft. [Flat-face and ring-joint sections](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=39), [Ring-joint dimensions](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=135)

Sculta IFC readback verified all 136 flat faces and 134 ring-joint facings. Checks included groove width and depth, bottom blends, bolt clearances, face position and closed topology. Where the ring land intersects the bolt pattern, generate a continuous revolved section and drill the bolt pattern through it. The 272 previous raised-face inputs produced identical Sculta scripts and preserved their receipt dimensions.

### Item 4.5 continuation. Generate ASME B16.20 Type R ring-joint gaskets

Read all 94 Type R designations in Table RJ-5-1. Generate the 94 octagonal sections and the 70 oval sections where there is a specified oval height. Use the tabulated octagonal corner radii and 23° bevel. Use semicircular ends on the oval section, with the tabulated overall width and height. Compare the gasket and groove designations against ASME B16.5 Table 5 and retain one R-36 octagonal representative. [ASME B16.20:2023](https://www.asme.org/codes-standards/find-codes-standards/b16-20-metallic-gaskets-pipe-flanges?productKey=L03023), [Type R sections and dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=16)

Sculta IFC readback verified all 164 sections for dimensions, corner geometry, volume and closed topology. The 134 linked ASME B16.5 weld-neck configurations matched their groove designations, with a maximum 0.03 mm difference between the two standards' tabulated pitch diameters. Keep one octagonal R-36 gasket for the NPS 4 Class 150 ring-joint flange.

### Item 4.5 continuation. Generate ASME B16.20 Type RX ring-joint gaskets

Use the 41 metric designations in Table RJ-5-3. Form the asymmetric section from the outside bevel height, radial width, nominal flat width, overall height and 23° bevels. Apply the tabulated corner radius. Drill one axial passage at the centre of the face flat on the nine designations with a tabulated hole. Check the asymmetric section, the passage position and diameter, and closed topology. Stage a single RX-88 gasket to show the passage. [Type RX drawing and dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=22)

Sculta IFC readback verified all 41 sizes for both bevels, section extrema, corner geometry, volume and closed topology, including all nine drilled gaskets. The RX-88 draft has a Ø139.29 mm outside diameter, 31.75 mm height and one Ø3 mm axial passage.

### Item 4.5 continuation. Generate ASME B16.20 Type BX ring-joint gaskets

Use the 24 metric designations in Table RJ-5-5. Form the 23° section using the pitch-independent outside diameter of the ring and outside diameter of the nominal flat. Generate the single axial passage through the flat midpoint and support corner radii from 8% to 12% of the gasket height. Check both radius endpoints and the default 10% geometry. Stage one BX-156 gasket. [Type BX drawing and dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=25)

Sculta IFC readback verified 72 configurations for all 24 designations at the three radius settings. It checked the diameters, axial passage, both bevels, section extrema, volume and closed topology. All 41 existing RX generator scripts, cutter meshes and receipts matched. Stage one BX-156 with a 1.862 mm corner radius.

### Item 4.5 continuation. Generate ASME B16.20 spiral-wound gaskets for ASME B16.5 flanges

Join the SI rows in Tables SW-2.1-1 and SW-2.1-4 by NPS and class. Generate separate closed solids for the winding envelope, centering ring and inner ring. Use the tabulated diameters, the 4.45 mm nominal winding thickness, and 2.97 to 3.33 mm ring thickness. Apply the mandatory inner-ring rules for PTFE and the listed large sizes and pressure classes. Default to the inner ring for graphite, with a caller option to omit it where permitted. Use a selected bead profile at the ring joints and verify the assembled envelope. Retain one NPS 4 Class 150 assembly draft. [Winding and inner-ring requirements](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=27), [Winding dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=30), [Inner-ring diameters](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=37)

Sculta IFC readback verified 408 assemblies across all 136 NPS and class combinations at nominal dimensions and the thickness limits. It checked the diameters, retaining beads, clearances, individual volumes and closed topology for all two- and three-solid assemblies. Stage the three-solid graphite assembly with a Ø174.8 mm centering ring.

### Item 4.5 continuation. Extend spiral-wound gaskets to ASME B16.47 Series A and B

Join the winding and ring bore dimensions in Tables SW-2.1-2, SW-2.1-3, SW-2.1-5 and SW-2.1-6. Cover the 84 designations in each series and the Class 900 limit at NPS 48. Apply the same winding and ring geometry at the large diameters and retain the existing spiral-wound gasket draft. [Series A winding dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=33), [Series B winding dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=35), [Series A and B inner-ring diameters](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=38)

Sculta IFC readback verified 504 assemblies across the 168 designations, including NPS 60 and the Class 900 boundary. The 408 existing B16.5 variants reproduced their previous scripts and receipts. Both series use the existing spiral-wound gasket catalogue draft.

### Item 4.5 continuation. Generate ASME B16.20 grooved metal gaskets with covering layers

Read the 136 ASME B16.5 combinations from Table GM-2.1-1. Model opposed concentric grooves, the two conforming covers and a centering ring. Use the Section GM-2 thickness ranges, the 90° groove, the 1.0 mm nominal pitch, and the 0.30 mm nominal depth and bottom radius in Figure GM-2.1-1. Use a one-piece core and centering ring and check the groove geometry, layer thicknesses and assembly topology. Stage one NPS 4 Class 150 gasket. [Groove detail and size table](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=49)

Sculta IFC readback verified 63 assemblies across all 21 NPS sizes at nominal dimensions and the thickness and groove limits. The script generator checked all 136 designations at the three settings. The covers conform to the tessellated grooves, with the selected cover thickness measured above the lands. Keep one three-solid NPS 4 Class 150 draft with 14 grooves per face.

### Item 4.5 continuation. Extend grooved metal gaskets to ASME B16.47 Series A and B

Use the 168 series, size and class designations in the SI portions of Tables GM-2.1-2 and GM-2.1-3. Use the existing core and cover geometry, with finer circumferential tessellation on the larger rings. Exercise both series at the largest sizes and the Class 900 boundary. Keep the existing grooved metal gasket draft. [Series A gasket dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=51), [Series B gasket dimensions](https://www.alekvs.com/wp-content/uploads/2026/09/1_ASME-B16.20-2023-Metallic-Gaskets-for-Pipe-Flanges.pdf#page=53)

Sculta IFC readback verified 108 assemblies across the 18 NPS sizes in each series. The script generator checked all 168 designations at nominal dimensions and the thickness and groove limits. The 408 prior B16.5 script cases reproduced their geometry and existing receipt values.

### Item 4.4 continuation. Generate ISO 17396 metric open-ended synchronous belts

Use the four T and four AT profiles in Tables 1 and 2 and the 31 width selections in Table 3. Generate a straight cut length from either a length or a pitch count. Include single-sided, aligned double-sided and staggered double-sided sections where the ISO table gives the overall height. Derive the complementary head or root width from tooth height and flank angle. Generate the head and root radii, partial teeth at cut faces and the alternative AT10 and AT20 single-sided heights. Stage one AT5 belt with staggered teeth. [ISO 17396:2024](https://www.iso.org/standard/88593.html), [Tooth sections and belt widths](https://cdn.standards.iteh.ai/samples/88593/f5dfe5f2a1864ef58b4556eed767b4ab/ISO-17396-2024.pdf#page=9)

Sculta IFC readback verified 95 belt cuts, including all 31 width selections, partial cuts, both double-sided arrangements, the two alternative backing heights and a 500 mm T2.5 cut. It checked the outer dimensions, tooth sections, phase, volume and closed topology. Stage the 30 × 16 mm staggered AT5 model.

### Item 4.4 continuation. Generate ISO 13050 profile G endless synchronous belts

Use the G8M and G14M belt sections and widths in Tables 1 and 2. Generate each flank from Equation 1, with the Table 1 root radius and the tip chord. Use the tabulated pitch-line differential for the circular belt section. Check the pitch diameter, chord, tooth profile, width and closed topology for both pitches, and keep one G8M representative. [ISO 13050:2022](https://www.iso.org/standard/82453.html), [Profile G tooth drawing and equation](https://cdn.standards.iteh.ai/samples/82453/0e1d2bcffa7845508a40c1398697a52b/ISO-13050-2022.pdf#page=10), [Nominal belt widths](https://cdn.standards.iteh.ai/samples/82453/0e1d2bcffa7845508a40c1398697a52b/ISO-13050-2022.pdf#page=11)

Sculta IFC readback verified 29 cases covering all nine nominal widths and the three pitch-length bands. It measured the equation flank, root arc, tip chord, tooth spacing, volume and closed topology. Stage the 36 mm wide G8M belt with 80 teeth and a 640 mm nominal pitch length.

### Item 4.4 continuation. Generate nominal ISO 13050 profile G synchronous pulleys

Use the Table 6 profile dimensions, the two G8M groove-count ranges, and the G14M groove range. Calculate the pitch and outside diameters from Equations 3 and 4 and compare listed sizes with Table 7. Use the Equation 2 flank with its lateral dimension fitted between the tabulated crest width and bottom chord. Use the tabulated minimum face widths and expose a bore diameter and optional guide flanges. The caller supplies guide-flange dimensions. Verify the groove widths, depth, tip arcs, bore and closed topology. Stage one G8M 34-groove pulley. [Pulley profile dimensions and curve](https://cdn.standards.iteh.ai/samples/82453/0e1d2bcffa7845508a40c1398697a52b/ISO-13050-2022.pdf#page=15), [Nominal pulley dimensions and widths](https://standards.theiteh.com/catalog/standards/iso/1ab35798-3583-4e07-b16b-3b18be61a4fe/iso-13050-2022)

Sculta IFC readback verified 71 pulleys, including the 64 listed groove counts, the G8M 89-to-90 groove boundary, bored and unbored cases, and one- and two-flange configurations. It checked the fitted flank, crest radius, groove depth, tip arcs, body volume and topology. The guide flanges use the caller-supplied dimensions. Stage the unflanged 34-groove G8M pulley with a Ø20 mm bore.

### Item 4.4 continuation. Generate ISO 13050 profile H endless synchronous belts

Use the five H and four DH sections in Table 9 and the 35 width selections in Table 10. Fit the root and tip arcs through the tabulated endpoints using the specified radii. Use the tabulated pitch-line differential and overall height. For DH sections, align the tooth trains and preserve both tooth heights while resolving the backing to the tabulated overall height. Check both annular sections, radii, phase, pitch length and closed topology. Stage one H8M belt. [Profile H tooth dimensions](https://previewnorm.com/iso/ISO%2013050-2022%20PDF.pdf#page=20), [Widths and tolerances](https://previewnorm.com/iso/ISO%2013050-2022%20PDF.pdf#page=21)

Sculta IFC readback verified 39 belts, covering all 35 width selections and all nine profiles. It checked the tabulated section points and radii, pitch length, double-sided phase, annular volume and closed topology. Stage the H8M profile with 80 teeth and a 30 mm width.

### Item 4.4 continuation. Generate ISO 19347 imperial-pitch trapezoidal synchronous belts

Use the seven belt sections in Tables 1 and 2, the pitch lengths in Tables 3 and 4, and the 24 width selections and heights from Tables 5 and 6. Generate single-sided belts and the aligned and staggered double-sided layouts in Figures 1–3. Form tangent root and tip arcs from the theoretical root width and flank angle. Use the pulley diameter differential to position the belt against the matching pulley crest and generate the belt as a circular free loop. Mark the tabulated pitch lengths separately from other caller-selected pitch counts. Verify the closed section, height, pitch, flank radii and phase. Stage one L-section belt. [ISO 19347:2015](https://www.iso.org/standard/64662.html), [Belt sections and dimensions](https://standards.theiteh.com/catalog/standards/iso/2318302b-5ae1-43ab-879f-738b38635520/iso-19347-2015), [Pulley pitch and crest diameter reference](https://cdn.standards.iteh.ai/samples/56003/86677ea4519e4cecb685f0db6a2f74f6/ISO-5294-2012.pdf#page=8)

Sculta IFC readback verified 44 belts covering all 24 widths, the seven pitch profiles, both double-sided layouts, a requested unlisted pitch count, and the 838.2 and 1,676.4 mm width-tolerance boundaries. The script generator exercised 116 checked tabular pitch counts in all three layouts. The receipt gives a length tolerance only when a checked table entry agrees with the profile pitch and tooth count. Stage one 300L075 belt with 80 teeth.

### Item 4.4 continuation. Generate ISO 19347 straight-sided synchronous pulleys

Use the seven straight-sided groove profiles in Table 10 and the flanged and unflanged face widths in Table 12. Cross-check the section and widths against ISO 5294:2012 Tables 2 and 4. Generate the pitch and crest diameters from the groove count and pitch-line differential. Construct the straight flanks and the tangent floor and crest radii directly in the pulley cross-section. Expose a through bore and optional caller-dimensioned flat guide flanges. Check the groove angle, radii, radial depth, face width and closed topology. Stage one L-section pulley. [ISO 19347:2015](https://www.iso.org/standard/64662.html), [Straight flank groove detail](https://cdn.standards.iteh.ai/samples/56003/86677ea4519e4cecb685f0db6a2f74f6/ISO-5294-2012.pdf#page=6), [Straight flank dimensions](https://cdn.standards.iteh.ai/samples/56003/86677ea4519e4cecb685f0db6a2f74f6/ISO-5294-2012.pdf#page=8)

Sculta IFC readback verified 39 straight-sided pulleys across all seven pitches and 24 nominal widths. It checked the straight flanks, floor and crest radii, bore, face widths, closed topology, and one- and two-flange configurations. Diameter calculations agreed with 21 checked entries in the pulley tables within 0.011 mm. The generator uses the table's maximum floor radius by default and accepts smaller radii down to a sharp floor. Stage the 32-groove L pulley with a 23.3 mm face width and a Ø20 mm through bore.

### Item 4.4 continuation. Add rack-generated ISO 19347 involute groove options

Read the Table 9 rack dimensions for all seven pitches and the groove-count boundaries for MXL and H. Roll the reference rack at the pitch circle, generate the involute flanks and the envelopes of its rounded crest and tip transitions, and trim any short loop where the active branches meet near the crest. Keep the existing bore, face and guide flange controls. Check the generated section against independent cutter poses and keep the existing L-section catalogue draft. [ISO 19347:2015](https://www.iso.org/standard/64662.html), [Reference rack and nominal dimensions](https://cdn.standards.iteh.ai/samples/56003/86677ea4519e4cecb685f0db6a2f74f6/ISO-5294-2012.pdf#page=7)

Sculta IFC readback verified 35 rack-generated pulleys against independently swept cutter poses. The largest measured radial difference was 0.0169 mm across the checked sections. The checks exercised both MXL and H rack boundaries, the 24 nominal widths, the bore and the optional guides. The straight-sided scripts and receipts reproduced their previous values. The existing straight-sided L-section model remains the catalogue representative.

### Item 4.5 continuation. Generate ASME B16.5 slip-on welding flanges

Use the SI size, slip-on bore, hub length and drilling tables through Class 1500, including the cross-referenced Class 400 and 900 sizes. Use the specified minimum bore and a straight hub by default. Allow a hub taper through 7° and the raised, flat and listed ring-joint facings in Section 6.4 and Tables 4 and 5. Verify the hole pattern, bore, face and hub. Stage one NPS 4 Class 150 slip-on flange. [ASME B16.5-2025](https://www.asme.org/codes-standards/find-codes-standards/b16-5-pipe-flanges-flanged-fittings-nps-1-2-nps-24-metric-inch-standard/2025), [Slip-on section and nominal dimensions](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=154), [Flange facings](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=31)

Sculta IFC readback verified 331 flanges across 110 nominal size/class combinations. It exercised the raised and flat facings on all 110 combinations, the 108 listed ring-joint facings, and the bore and hub taper limits. Dimensions include the Section 7.7.1 upper bore tolerances. The earlier welding neck scripts, cutter meshes and receipt values reproduced their previous results. Stage the NPS 4 Class 150 raised-face slip-on model with a Ø116.1 mm through bore.

### Item 4.5 continuation. Generate ASME B16.5 socket-welding flanges

Use the 46 documented NPS and class combinations, including those cross-referenced to Class 600 and Class 1500 tables. Use socket dimensions B2 and D, and use the B through bore where the table supplies it. Require the caller to provide the mating bore where the table assigns it to the purchaser. Generate the socket counterbore and shoulder, the hub and drill pattern, and the raised, flat and listed ring-joint facings. Verify the shoulder depth and diameters, bolt hole position, faces and closed topology. Stage one NPS 2 Class 150 socket-welding flange. [ASME B16.5-2025](https://www.asme.org/codes-standards/find-codes-standards/b16-5-pipe-flanges-flanged-fittings-nps-1-2-nps-24-metric-inch-standard/2025), [Socket section and dimensional callouts](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=154), [Socket and bore tolerances](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=35)

Sculta IFC readback verified 137 flanges across all 46 nominal size/class combinations and 44 listed ring-joint facings. It checked the socket and shoulder station, mating bore, hub, bolt pattern, solid topology and socket tolerances at both limits. Pipe outside-diameter metadata for both slip-on and socket-welding flanges uses the B36.10 dimension in place of the B16.5 welding-neck chamfer diameter. The earlier slip-on scripts and cutter meshes reproduced their previous geometry. Stage the NPS 2 Class 150 raised-face model with a Ø61.9 mm socket, an 18 mm socket depth and a Ø52.6 mm through bore. [Welded and seamless pipe dimensions](https://webstore.ansi.org/standards/asme/ASMEB36102022)

### Item 4.5 continuation. Generate ASME B16.5 lapped joint flanges

Use the lapped flange thickness, hub length, minimum bore and bore corner radius from the SI tables. Generate the flat loose flange with its rounded stub-end clearance, optional hub taper and the prescribed bolt pattern. Keep the stub end as a separate pipe fitting under ASME B16.9. Verify the pipe-side radius, through bore, thickness and bolt circle. Stage one NPS 4 Class 150 lapped joint flange. [ASME B16.5-2025](https://www.asme.org/codes-standards/find-codes-standards/b16-5-pipe-flanges-flanged-fittings-nps-1-2-nps-24-metric-inch-standard/2025), [Lapped flange section and dimensions](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=154), [Flat lapped flange face](https://www.alekvs.com/wp-content/uploads/2026/03/ASME_B16.5_2025_Pipe-Flanges-and-Flanged-Fittings.pdf#page=32)

Sculta IFC readback verified 273 lapped flanges across all 136 nominal size/class combinations at the minimum and maximum permitted bore, including the 7° hub taper limit. It measured the rounded bore corner, the full bolt circle, flange thickness and closed topology. Slip-on and socket-welding geometry, cutter meshes and receipt values reproduced their previous results. Stage the cylindrical-hub NPS 4 Class 150 flange with a Ø116.8 mm minimum bore and an 11 mm corner radius.

### Item 4.5 continuation. Generate ASME B16.9 lap joint stub ends

Use the 21 nominal sizes in Table 6.1-9, both short and long lengths, and the barrel, lap and fillet limits. Take the pipe wall thickness from the caller. Generate the flat gasket face, rounded lap shoulder and ASME B16.25 weld end. Allow the caller to specify an increased length where needed for the backing flange and verify mating clearance against the preceding lapped flange recipe. Stage one NPS 4 short-pattern stub end. [ASME B16.9](https://www.asme.org/codes-standards/find-codes-standards/b16-9-factory-made-wrought-buttwelding-fittings), [Table 6.1-9](https://www.gxpipetech.com/uploads/file/20250724/piping-solutions-asme-b16.9-2024-factory-made-wrought-buttwelding-fittings.pdf#page=31), [ASME B16.25 weld ends](https://www.asme.org/codes-standards/find-codes-standards/b16-25-buttwelding-ends)

Sculta IFC readback verified 127 stub ends covering all 21 NPS sizes in both patterns, including the square and prepared weld ends, lap tolerances and agreed longer lengths. The 136 nominal stub-to-flange interface checks found at least 0.765 mm radial clearance and 3.05 mm of radial bearing land. Stage the NPS 4 short pattern with a 76 mm length, a Ø157 mm lap and a 6.02 mm wall.

### Item 4.4 continuation. Generate ISO 53 external spur gears

Use the four ISO 53 basic rack profiles and both module series in ISO 54. Start with external straight teeth and a cylindrical body. Generate the involute flanks and the envelope of the rounded rack tip using an ISO 53-derived tool profile. Expose the module, tooth count, face width, bore, profile shift and tooth thinning. Check reference and base diameters, pitch thickness, tip and root circles, the root transition and closed topology. Stage one module 2, 32-tooth type A gear. [ISO 53:1998](https://www.iso.org/standard/22643.html), [Basic rack profiles A through D](https://law.resource.org/pub/in/bis/S01/is.2535.1.2004.pdf#page=10), [ISO 54:1996 module series](https://cdn.standards.iteh.ai/samples/22644/6739e15772394d1da7ca534f2de3a1dd/ISO-54-1996.pdf#page=4), [ISO 21771-1:2024 involute geometry](https://www.iso.org/standard/84949.html)

Sculta IFC readback verified 51 gears across the 36 module values and all four rack profiles. It checked the reference tooth thickness, the involute at the tip, the bore and the rounded root envelope against an independent rack sweep. The maximum measured radial difference from that sweep was 0.0045 times the module. The cases include undercut at eight teeth and positive and negative profile shifts. Earlier ISO 19347 pulley scripts and receipts reproduced their previous results. Stage the module 2 type A gear with 32 teeth, a 16 mm face and a Ø15 mm bore.

### Item 4.4 continuation. Generate ISO 53 straight gear racks

Use the four ISO 53 basic rack profiles and both module series in ISO 54. Extrude the straight, 20° rack teeth with the specified tangent root radius. Accept the rack length or a whole pitch count, tooth phase at the first cut, face width and backing thickness. Verify the partial end teeth, sharp tips, reference tooth thickness, root clearance and closed topology. Stage one module 2 type A rack. [ISO 53:1998](https://www.iso.org/standard/22643.html), [Basic rack profiles A through D](https://law.resource.org/pub/in/bis/S01/is.2535.1.2004.pdf#page=10), [ISO 54:1996 module series](https://cdn.standards.iteh.ai/samples/22644/6739e15772394d1da7ca534f2de3a1dd/ISO-54-1996.pdf#page=4)

Sculta IFC readback verified 50 racks across both ISO 54 module series, the four rack profiles, phase shifts, short and long cuts, partial end teeth and a 500 mm cut. The maximum measured tooth height difference at a cut vertex was 0.00041 times the module. Earlier spur gear and T/AT timing belt scripts and receipt values reproduced their previous results. Stage the module 2 type A rack with 20 pitches, a 16 mm face and a 10 mm backing.

### Item 4.4 continuation. Extend ISO 606 transmission chains and sprockets to SKF ANSI series

Read the SKF ANSI rows for A-series roller chains and C-series bush chains, including the ANSI 41 narrow roller chain. Use the exact inch pitch from the ANSI designation and the tabulated roller or bush diameter, plate stack and transverse pitch. Model C-series bushes as the sprocket contact surfaces. Keep B-series geometry and the existing chain and sprocket catalogue representatives. Check both chain start links, the single- and multi-strand plate stacks, and sprocket pitch and seating. [ISO 606:2015](https://www.iso.org/standard/61232.html), [SKF ANSI roller and bush chain dimensions](https://cdn.skfmediahub.skf.com/api/public/095119402ce10246/pdf_preview_medium/095119402ce10246_pdf_preview_medium.pdf#page=76)

Sculta IFC readback verified 84 chain assemblies and 48 sprockets across 42 ANSI catalogue designations. Each chain was checked with inner and outer starting links, including C-series contact bushes without separate rollers. The ISO and ANSI aliases reproduced the same scripts and receipts. The 150-tooth 48A-3 sprocket uses five axial relief segments to fit the Sculta OBJ face limit. The nine-tooth 04C-3 gear uses an interior tip diameter with a positive land. The sampled B-series geometry and the existing catalogue representatives retain their previous geometry.

### Item 4.4 continuation. Generate ISO 22883 industrial castor top plates

Use the six triangular and six rectangular classes in Tables 1 and 2, the tabulated hole centres and fixing bolt sizes, and the corresponding wheel diameters. Use ISO 273 medium clearances for circular bores and slot widths. Generate round-hole or slotted plates with caller-selected thickness and corner radius. For triangular plates, keep the fixed corner hole round and apply the tabulated minimum slot span to the other two holes. Check the maximum envelope, hole centres, clearance, slot variation and closed topology. Stage one R44 top plate. [ISO 22883:2004](https://www.iso.org/standard/36542.html), [Triangular plate table](https://cdn.standards.iteh.ai/samples/36542/0ef5dd7fcd47480e9c03fc04123f88ab/ISO-22883-2004.pdf#page=7), [Rectangular plate table](https://cdn.standards.iteh.ai/samples/36542/0ef5dd7fcd47480e9c03fc04123f88ab/ISO-22883-2004.pdf#page=8), [ISO 273:1979 clearances](https://www.iso.org/standard/4183.html)

Sculta IFC readback verified 36 plates across all 12 classes and 16 fixing-bolt selections, including round holes, slots and rounded corners. The generator checked the tabulated wheel diameter combinations. Stage the R44 plate with a 175 × 140 mm envelope and four Ø13.5 mm holes on 140 × 105 mm centres. The selected thickness is 8 mm and the corner radius is 4 mm.

### Item 4.4 continuation. Generate ISO 22883 solid castor stems

Use the Table 3 wheel and stem diameters, the 1.5-diameter minimum stem length, and the bore and location limits from Figure 3. Generate plain stems, through-bored stems and M8 cross-hole envelopes. Expose the collar dimensions, stem length and selected manufacturing dimensions. Check the stem and collar datums, cross-hole position and closed topology. Stage one Ø27 mm cross-bored stem for a Ø200 mm castor wheel. [ISO 22883:2004](https://www.iso.org/standard/36542.html), [Stem diameter and tolerances](https://cdn.standards.iteh.ai/samples/36542/0ef5dd7fcd47480e9c03fc04123f88ab/ISO-22883-2004.pdf#page=9), [Fixing hole forms](https://cdn.standards.iteh.ai/samples/36542/0ef5dd7fcd47480e9c03fc04123f88ab/ISO-22883-2004.pdf#page=10)

Sculta IFC readback verified 58 castor stems across 19 wheel-and-stem combinations and all three cross-hole forms. It checked the 1.5-diameter stem length, manufactured diameter limit, both cross-hole position limits and the through bore. The M8 model uses a smooth basic minor-diameter bore. Stage the Ø27 mm stem with a 45 mm length and a Ø8 mm plain fixing hole centred 19 mm above the collar.

### Item 4.4 continuation. Extend castor top plates to ISO 22884 R51–R54

Add the four rectangular classes from ISO 22884 Table 2 and the listed fixing bolt combinations. Use the existing circular-hole and slot geometry, with ISO 273 medium clearances through M20. The high-speed plate table gives mounting dimensions without assigning a wheel diameter to each class. Keep the existing castor top plate catalogue representative. [ISO 22884:2004](https://www.iso.org/standard/36543.html), [R51–R54 top plate dimensions](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=6)

Sculta IFC readback verified 28 ISO 22884 plates across all 13 plate-and-bolt combinations, both hole forms and two longer slot settings. All ISO 22883 plate scripts and receipt values reproduced their previous results across the corresponding wheel combinations.

### Item 4.4 continuation. Generate ISO 22884 industrial castor wheels

Use the Table 4 wheel, hub and bore combinations and the diameter and hub width tolerances in Section 4.5. Generate a hub and a separate rounded tread band. Expose tread width, radial thickness, shoulder radius and hub envelope as design inputs. Check the bore, tread diameter, axial nesting, tolerances and both closed solids. Stage one Ø200 mm wheel with a 75 mm hub and Ø25 mm bore. [ISO 22884:2004](https://www.iso.org/standard/36543.html), [Wheel dimensions](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=8), [Wheel and hub tolerances](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=9)

Sculta IFC readback verified 115 wheel assemblies across all 56 listed wheel, hub and axle combinations. The checks included positive and negative wheel diameter deviations, the 2% hub-width tolerance, stepped bores, tread shoulders and two closed solids with a common cylindrical interface. Stage the Ø200 mm wheel with a 75 mm hub, a Ø25 mm bore and a 60 mm tread.

### Item 4.4 continuation. Generate ISO 22884 fixed and swivel castor assemblies

Use the verified R51–R54 top plate and Table 4 wheel recipes. For swivel models, apply the Table 3 offset limits and allow the assembly to rotate below the mounting plate. Include the fork, axle and a simplified pivot envelope. Expose installation height, fork thickness and running clearance as design inputs. Check the mounting pattern, wheel and hub, axle alignment, ground and plate datums, and clearance in both fixed and swivel forms. Stage one R53 swivel castor with a Ø200 mm wheel. [ISO 22884:2004](https://www.iso.org/standard/36543.html), [Plate dimensions](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=6), [Swivel offset limits](https://cdn.standards.iteh.ai/samples/36543/3cff9d0f352c4b4fa768cc76b83f3ed4/ISO-22884-2004.pdf#page=7)

Sculta IFC readback verified 117 fixed and swivel assemblies across all 56 wheel, hub and axle combinations. The checks covered mounting patterns, the full swivel offset range by wheel size, multiple swivel angles, running clearances and closed component meshes. The R53 draft uses a Ø200 mm wheel, a 235 mm overall height, a 60 mm swivel offset and four M16 clearance holes on 160 × 120 mm centres.

### Item 4.2 continuation. Generate DIN 580 lifting eye bolts

Use the current DIN 580:2024-05 designation list and cross-check the 25 sizes against BIAT's dimensional drawing and table. Use the edition-specific table for collar thickness, neck width, thread relief and tolerance limits. Generate one closed eye bolt with a forged-style eye, collar, relief and a nominal metric thread envelope. Check the eye opening, collar bearing face, shank and same-family size range. Stage one M16 representative. [DIN 580:2024-05](https://www.dinmedia.de/en/standard/din-580/376535165), [BIAT dimension drawing](https://www.biat.de/wp-content/uploads/2025/02/DIN580_2024_05_Bedienungsanleitung.pdf#page=3), [BIAT size table](https://www.biat.de/wp-content/uploads/2025/02/DIN580_2024_05_Bedienungsanleitung.pdf#page=4), [Ganter dimensioned views](https://live-katalog.ganternorm.com/pdf/ganter/EN/580.pdf#page=1)

Sculta IFC readback verified 76 lifting eye bolts across the 25 sizes from M6 to M100×6. The checks covered nominal and limit shank lengths, the relief diameter range, maximum relief lengths, eye opening, collar bearing face and closed geometry. The M16 draft uses a Ø35 mm eye opening, a Ø35 mm bearing face and a 27 mm shank. The ring and collar use simplified transition geometry and the thread uses a smooth nominal envelope.

### Item 4.2 continuation. Generate DIN 582 lifting eye nuts

Verify the 25 nominal designations against the current DIN 582:2024-05 dimension sources. Reuse the eye bolt's ring construction with the eye nut's collar height and internal mounting thread. Generate the axial bore through to the eye opening. Verify the bearing face, collar height, eye width and both openings. Stage one M16 representative. [DIN 582:2024-05](https://www.dinmedia.de/en/standard/din-582/376535123), [BIAT dimension drawing](https://www.biat.de/wp-content/uploads/2025/02/DIN582_2024_05_Bedienungsanleitung.pdf#page=3), [BIAT size table](https://www.biat.de/wp-content/uploads/2025/02/DIN582_2024_05_Bedienungsanleitung.pdf#page=4), [Ganter dimensioned views](https://live-katalog.ganternorm.com/pdf/ganter/EN/582.pdf#page=1)

Sculta IFC readback verified 51 eye nuts across all 25 designations in basic minor and nominal major bore modes. Each model has an axial bore from the bearing face into the transverse eye and one connected, closed surface. The shared eye mesh also passed the 76 DIN 580 readbacks. The M16 draft uses a Ø35 mm eye opening and bearing face, a 13 mm collar and the basic minor thread diameter.

### Item 4.2 continuation. Generate ISO 3266 grade 4 eyebolt geometry

Use Figure 2 and Table 2 for the 17 thread sizes, eye and collar limits, shank length and thread run-out. Check Amendment 1 for dimensional changes. Use ISO 724's rounded-root design profile as the reference for the reduced shank diameter. Generate a closed eye, a rounded shoulder, a planar bearing annulus and recessed run-out. Allow the caller to choose compliant interface dimensions and the collar thickness. Stage one M20 representative. [ISO 3266:2010](https://www.iso.org/standard/36657.html), [Amendment 1:2015](https://www.iso.org/standard/65555.html), [Figure 2](https://cdn.standards.iteh.ai/samples/36657/d2e54901c1fe40c78b656f4fa352faa7/ISO-3266-2010.pdf#page=11), [Table 2](https://www.qualitycontrol-iraq.com/wp-content/uploads/2024/09/pdf-bs-en-iso-3266-2010_compress.pdf#page=15), [ISO 724:2023](https://www.iso.org/standard/85104.html)

Sculta IFC readback verified 69 eyebolts across all 17 sizes, including enlarged eyes, alternate collar and section dimensions, and additional run-out radii. The checks measured the circular eye, bearing annulus, recessed shank and both curved transitions. Amendment 1 changes test clauses. The M20 draft has a Ø25 mm eye opening, Ø18 mm eye section, Ø38 mm collar and 30 mm shank.

### Item 4.4 continuation. Generate ISO 2415 dee shackles

Use ISO 2415:2022 Figure 1 and Table 1 for the 19 dimensional rows and grade designations. Generate the round semicircular crown, straight legs, coaxial eyes and a separate Type W screw pin. Expose actual body diameter, pin diameter, gap, eye diameter and inside length using the preferred dimensions. Verify the bores, leg spacing, crown and pin and stage a single dee shackle. Then extend the same recipe to the bow body and the other standard pin forms. [ISO 2415:2022](https://www.iso.org/standard/82847.html), [Dee drawing](https://cdn.standards.iteh.ai/samples/82847/1de7124a11174ffdb20c2e7b7323494e/ISO-2415-2022.pdf#page=7), [Preferred dimensions and holes](https://cdn.standards.iteh.ai/samples/82847/1de7124a11174ffdb20c2e7b7323494e/ISO-2415-2022.pdf#page=9), [Pin forms](https://cdn.standards.iteh.ai/samples/82847/1de7124a11174ffdb20c2e7b7323494e/ISO-2415-2022.pdf#page=10)

Sculta IFC readback verified 58 assemblies across all 19 dimensional rows. The checks covered the typical set, tabulated limits, both coaxial bores, the semicircular crown, pin grip and the handle opening. The representative has a Ø16 mm body, a Ø19 mm pin, a 27 mm eye gap and a 57 mm inside length. The eye thickness and pin head contour are CAD dimensions. The threaded connection uses a smooth envelope.

### Item 4.4 continuation. Generate ISO 2415 bow shackles

Reuse the ISO 2415 Table 1 body, eye and pin dimensions. Apply the Table 1 minimum inner bow diameter and Figure 2 location for the pin and inside-length measurement. Check the bow crown radius, smooth transitions to the eyes and clearances under the same Type W pin interface. Stage a single bow body representative. [ISO 2415:2022](https://www.iso.org/standard/82847.html), [Bow drawing](https://cdn.standards.iteh.ai/samples/82847/1de7124a11174ffdb20c2e7b7323494e/ISO-2415-2022.pdf#page=8), [Preferred dimensions](https://cdn.standards.iteh.ai/samples/82847/1de7124a11174ffdb20c2e7b7323494e/ISO-2415-2022.pdf#page=9)

Sculta IFC readback verified 77 bow shackles across all 19 dimensional rows, including limit dimensions and larger crown radii. It also repeated the 58 dee shackle checks with the shared generator. The bow draft has a Ø16 mm body, a Ø19 mm Type W pin, a 27 mm eye gap, a 57 mm inside length and a 19.5 mm inner crown radius.

### Item 4.4 continuation. Generate the ISO 2415 shackle pin options

Apply Figure 3 to the existing dee and bow generators. Add the Type V screw pin with eye, Type X hex bolt with nut and split retainer, and Type Y 90° countersunk slotted pin. Keep Type W as the default. Check the mating eye for each head, the Type X cross-hole and nut, and the Type Y recessed seat. Keep the two existing body representatives. [ISO 2415:2022](https://www.iso.org/standard/82847.html), [Typical pin forms](https://cdn.standards.iteh.ai/samples/82847/1de7124a11174ffdb20c2e7b7323494e/ISO-2415-2022.pdf#page=10)

Sculta IFC readback verified 231 assemblies for the three additional pin forms across both bodies and all 19 size rows. It checked the Type V eye, the Type X hex nut and cross-hole alignment, and the Type Y flush seat and slot. The retainer is shown with straight legs. All 38 Type W default scripts and arm meshes reproduced byte-for-byte, and both body packages passed the catalogue checks.

### Item 4.4 continuation. Generate DIN 1480 open turnbuckle bodies

Use the current DIN 1480:2005-09 edition for the 12 body sizes from M6 to M56. Cross-check the external dimensions, window width, rail section depth and both threaded ends against dimensioned drawings. Use the tabulated maximum cylindrical end length and minimum threaded depth with the allowed frame dimensions. Generate the two opposite-hand bores in a single open frame. Verify the coaxial bores, frame window, rail section and both thread engagement depths. Stage one M16 open frame. [DIN 1480:2005-09](https://www.dinmedia.de/en/standard/din-1480/77536766), [Dimensioned drawing](https://www.wegertseder.com/Download/techdat/DIN-1480-Spannschloesser-geschmiedet-offen-ohne-Zubehoer.pdf#page=1), [Edition-specific dimension table](https://www.fasten.it/en/norms/norm/din_1480)

Sculta IFC readback verified 49 open frames across the 12 sizes, including minimum and maximum frame dimensions, both smooth bore representations and longer thread engagements. It checked the planar bearing ends, coaxial bores, frame width, window and elliptical rail depth. The M16 draft is 170 mm long with a 42 mm frame width, a 20 mm window, and 27 mm of engagement at each end.

### Item 4.4 continuation. Generate DIN 1478 closed turnbuckle bodies

Use the 15 sizes in DIN 1478:2005-09 Table 1, with the tube form through M48 and the round-bar form from M56. Generate the coaxial opposite-hand thread envelopes, 120° end entries, centre wrench opening and one inspection hole at each end. Use the tabulated wall, outer diameter and body length, with nominal inspection positions and minimum thread engagement. Stage one M20 body. [DIN 1478:2005-09](https://www.dinmedia.de/en/standard/din-1478/77536392), [Dimensioned tube and bar sections](https://dinmark.com.ua/files/standarts/488/din1478-pn-82268.pdf#page=1), [Böllhoff tube-body dimensions](https://eshop.boellhoff.de/out/media/pdf/DIN_1478_Stahl_gv___en.pdf#page=1)

Sculta IFC readback verified 61 bodies across the 15 sizes, including both body forms, dimensional limits, major and minor bore envelopes, the 120° entries and inspection holes that open through one wall. The M20 draft has a 200 mm length, a Ø33.7 mm tube, two Ø27 mm ends, a Ø12 mm wrench hole and two Ø4 mm inspection holes.

### Item 4.4 continuation. Generate DIN 1479 hexagon turnbuckle bodies

Use the eight sizes and across-flats dimensions from DIN 1479:2005-09 Table 1. Model the overlapping thread envelopes through M16 and the relieved central bore from M20. Include the two inspection holes and the circumferential groove across the hexagon corners at the left-hand end. Check hexagon size, bore configuration, inspection positions and groove. Stage a single recessed M20 body. [DIN 1479:2005-09](https://www.dinmedia.de/en/standard/din-1479/77536633), [Figure 1](https://bugel.kz/static/uploads/uploaded_files/standarts/DIN%201479.pdf#page=4), [Table 1](https://bugel.kz/static/uploads/uploaded_files/standarts/DIN%201479.pdf#page=5)

Sculta IFC readback verified 33 bodies across all eight sizes, including both thread configurations, dimensional limits, major and minor bores and alternative engagement settings. It checked the left-hand groove across the six corners and the inspection holes through a single flat. The M20 draft has a 95 mm length, a 30 mm width across flats and a Ø21 mm central recess.

### Item 4.4 continuation. Generate DIN 34828 weld-on turnbuckle studs

Read the M6 to M56 dimensions from DIN 34828:2005-09 Table 1 and compare the publisher's 2026-08 revision notice. The notice identifies editorial, delivery and marking changes. Generate nominal stud envelopes with the tabulated overall length and thread length, reduced shank at the basic pitch diameter, bounded run-out and the RL end. Support both thread hands. Check dimensional compatibility with the three turnbuckle body recipes. Stage one M20 stud. [DIN 34828:2026-08 revision notice](https://www.dinmedia.de/de/norm/din-34828/402540944), [DIN 34828:2005-09 dimensions](https://www.globalfastener.com/standards/detail_3751.html), [ISO 4753:2011 end forms](https://www.iso.org/standard/55928.html)

Sculta IFC readback verified 49 studs across all 12 sizes. The checks covered length and thread limits, the flat RL end, the reduced shank, and the pitch, root and handedness of the optional helical thread. The generator also checked nominal mating dimensions for 32 combined stud and body rows from DIN 1480, DIN 1478 and DIN 1479. The M20 draft has a 220 mm length and a 120 mm right-hand thread envelope.

### Item 4.6 continuation. Generate ISO 13918 Type PD partially threaded arc weld studs

Use ISO 13918:2017 Figure 3 and both pages of Table 5. Check Amendment 1 for changes to Type PD. Generate the 140° nominal stock tip and the installed form with the documented weld collar dimensions. Use the tabulated installed-length designations and the specified thread length or unthreaded length plus two pitches. Verify both states, the reduced shaft and thread zones, the stock tip angle and the installed envelope. Stage one M12 installed stud. [ISO 13918:2017](https://www.iso.org/standard/67251.html), [Amendment 1:2021](https://www.iso.org/standard/81942.html), [Figure 3 and Table 5](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=16), [Table 5 continuation](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=17)

Sculta IFC readback verified 223 Type PD studs, including both states for all 90 size and length combinations. The remaining cases checked the angle and neck limits, the stock length tolerance at 140°, collar variation and agreed custom lengths. The M12 installed draft is 50 mm long with a 40 mm nominal threaded portion, a Ø10.86 mm neck and a Ø15.5 × 4.5 mm guidance collar.

### Item 4.6 continuation. Generate ISO 13918 Type FD fully threaded arc weld studs

Use Figure 1 and Table 3 for the six thread sizes and continuous nominal installed-length ranges. Generate the stock conical tip using the nominal thread diameter and the installed form with the Table 3 guidance collar. Keep the fully threaded shank as a smooth nominal envelope. Verify both states, length limits, tip angle and collar dimensions. Stage one M10 installed stud. [ISO 13918:2017](https://www.iso.org/standard/67251.html), [Amendment 1:2021](https://www.iso.org/standard/81942.html), [Figure 1 and Table 3](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=14)

Sculta IFC readback verified 79 Type FD studs across all six sizes, including both states, length and angle limits and agreed custom lengths. The M10 draft uses a 40 mm installed height and the Ø13 × 4 mm guidance collar. All 180 nominal Type PD scripts and receipts reproduced exactly after sharing the tip and collar construction.

### Item 4.6 continuation. Generate ISO 13918 Type MD virtually fully threaded arc weld studs

Use Figure 2 and Table 4 for the five M6 to M16 size ranges. Reuse the stock-tip and installed-collar geometry from Type FD, with the smaller weld-end diameter and the measured cylindrical neck length from Table 4. Include the transition to the full thread envelope. Verify both states, the tip angle, the reduced neck and the exposed shank. Stage one M12 installed stud. [ISO 13918:2017](https://www.iso.org/standard/67251.html), [Amendment 1:2021](https://www.iso.org/standard/81942.html), [Figure 2 and Table 4](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=15)

Sculta IFC readback verified 66 Type MD studs across all five sizes, in both states and at the tip, neck and stock-length limits. The M12 draft uses a 40 mm installed height, a Ø10.86 mm neck and the Ø14.5 × 4.2 mm guidance collar. All 36 nominal Type FD scripts and receipts reproduced exactly.

### Item 4.6 continuation. Generate ISO 13918 Type RD reduced-shaft arc weld studs

Use Figure 4 and Table 6 for the seven M6 to M24 sizes, including the Table 17 shallow-ferrule alternatives for M16, M20 and M24. Reuse the stock-tip and installed-collar geometry. Apply the smaller Type RD shaft and the tabulated reduced length plus two pitches. Verify both states and the shallow variants. Stage one M16 installed stud. [ISO 13918:2017](https://www.iso.org/standard/67251.html), [Amendment 1:2021](https://www.iso.org/standard/81942.html), [Figure 4](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=17), [Table 6](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=18), [Table 17](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=30)

Sculta IFC readback verified 110 Type RD studs across seven sizes, including both states, the three shallow-ferrule alternatives and agreed custom lengths. It checked the reduced tip, full thread envelope and where the installed collar meets the run-out. The M16 draft uses a 50 mm installed height and the Ø18 × 5 mm guidance collar.

### Item 4.6 continuation. Generate ISO 13918 Type UD unthreaded arc weld studs

Use Figure 5 and Table 7 for the six shaft diameters and installed lengths of at least 20 mm. Apply the shaft diameter tolerance, 140° stock tip and guidance collar. Verify both states and continuous lengths. Stage one Ø12 × 60 mm installed stud. [ISO 13918:2017](https://www.iso.org/standard/67251.html), [Amendment 1:2021](https://www.iso.org/standard/81942.html), [Figure 5](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=18), [Table 7](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=19)

Sculta IFC readback verified 79 Type UD studs across all six diameters. It checked the before- and after-welding states, diameter limits, stock tips, guidance collars and longer shafts. The Ø12 mm draft uses a 60 mm installed height and the Ø16 × 5 mm guidance collar.

### Item 4.6 continuation. Generate ISO 13918 Type ID internally threaded arc weld studs

Use Figure 7 and Table 9 for the seven shaft and thread combinations, including both shaft diameters for M8 and M10. Generate the stock conical tip and installed collar with the same blind axial threaded hole. Check the shaft limits, tabulated minimum lengths, thread depth and remaining material below the blind bore. Stage one Ø12 mm body with M8 thread. [ISO 13918:2017](https://www.iso.org/standard/67251.html), [Amendment 1:2021](https://www.iso.org/standard/81942.html), [Figure 7 and Table 9](https://www.normsplash.com/FreeDownload/158148185/ISO-13918-2017-en.pdf#page=20)

Sculta IFC readback verified 92 Type ID studs across all seven shaft and thread combinations, including both states, diameter limits, minor and major bore envelopes and longer bodies. The checks measured the blind-hole floor and the material left above the welding tip or collar. The Ø12 mm draft has an M8 thread, a 25 mm installed height and the Ø16 × 5 mm guidance collar.

### Item 4.4 continuation. Generate EN 13411-1 formed wire-rope thimbles

Use Figure 1 to generate the continuous 8 to 60 mm nominal rope range. Apply the clear eye width, eye length, included angle, groove opening and groove depth directly to the CAD. Form a continuous U-section from crown to the joint. Support pointed and truncated ends, with caller-selected wall thickness and joint gap. Verify the eye and rope interfaces in both forms. Stage one pointed representative for Ø16 mm rope. [DIN EN 13411-1:2009-02](https://www.dinmedia.de/en/standard/din-en-13411-1/112657300), [EN 13411-1:2002+A1:2008 Figure 1](https://cdn.standards.iteh.ai/samples/31817/95ac6fd38540458aa9846ba2e24dc5f6/SIST-EN-13411-1-2003-A1-2008.pdf#page=8)

Sculta IFC readback verified 62 parts across both end forms and the dimensional extremes. The pointed Ø16 mm draft has a 48 × 84 mm nominal clear eye, a 42° included angle and a 17.6 × 8.8 mm groove. Both draft search engines returned all 264 representatives with verified asset links.

### Item 4.4 continuation. Generate EN 13411-9 solid wire-rope thimbles

Use Annex A Figure A.1 for the outside width and length and the rope groove opening and depth. Generate a solid tapered outline with a round transverse pin bore, a peripheral groove and a flat heel. Accept a nominal rope diameter and caller-selected width, length, groove, pin diameter and body dimensions. Treat the pin bore, side lands and heel width as design parameters. Check section dimensions, the two groove exits at the heel and the material around the bore. Stage one Ø20 mm rope representative. [DIN EN 13411-9:2021-08](https://www.dinmedia.de/en/standard/din-en-13411-9/328708177), [EN 13411-9:2021 Figure A.1](https://cdn.standards.iteh.ai/samples/67463/a1acdc3d6d334c36bcbcc78ef005cd95/SIST-EN-13411-9-2021.pdf#page=11)

Sculta IFC readback verified 41 parts across ten rope diameters and four configurations, including the Annex A ratio limits. It checked the continuous pin bore, the positive material under the groove, the exit on each flank and the closed IFC mesh. The Ø20 mm rope draft has a 64 × 134.4 mm outline, a 22 × 9 mm groove and a Ø25 mm pin bore.

### Item 4.4 continuation. Generate EN 13411-3 unpressed oval wire-rope ferrules

Read Figure A.4 and Table A.1 for the common cylindrical blank used by Types A and B. Use the 34 tabulated ferrule size codes from 2.5 through 60 as designations. Generate the straight-through obround opening, parallel wall and cylindrical blank length, with optional dimensions within the tabulated tolerances. Verify both cross-section axes, wall thickness and axial length. Stage one size 20 blank. The dimensional evidence is the earlier Annex A paired with the current publisher’s revision notice. [DIN EN 13411-3:2023-03 revision notice](https://www.dinmedia.de/de/norm/din-en-13411-3/361575690), [Figure A.4](https://www.pouladrasan.com/wp-content/uploads/2018/standards/BS%20DIN%20EN%2013411-3_2009.pdf#page=22), [Table A.1](https://www.pouladrasan.com/wp-content/uploads/2018/standards/BS%20DIN%20EN%2013411-3_2009.pdf#page=23)

Sculta IFC readback verified 103 blanks across all 34 designations and the upper and lower dimensional limits. It checked the open obround bore, uniform wall, length and enclosed volume. The size 20 draft has a 43.4 × 21.7 mm bore, an 8.4 mm wall and a 70 mm unpressed length.

### Item 4.4 continuation. Generate EN 13411-5 design 1 U-bolt wire-rope grips

Read Annex A Figures A.1 to A.4 and Table A.1. Generate the 13 sizes with a separate U-bolt, saddle bridge and pair of collar nuts. Use the tabulated U-bolt bend, leg ends and threaded lengths, the bridge bore spacing and saddle radii, and the collar nut envelope. Provide adjustable bridge position along the threaded ends. Check the four IFC products for the bend envelope, assembly clearances and placement. Stage one size 12 assembly. [DIN EN 13411-5:2009-02 amendment notice](https://www.dinmedia.de/de/norm/din-en-13411-5/112658828), [Annex A drawings](https://growsafehse.com/wp-content/uploads/2024/05/BS-EN-13411-5-2003Termination-For-Steel-Wire-Ropes-Safety-U-Bolt-Wire-Rope-Grips-min.pdf#page=12), [Equivalent adoption and Table A.1](https://meganorm.ru/mega_doc/norm_update_05072025/gost_gosudarstvennyj-standart/0/gost_EN_13411-5-2015_mezhgosudarstvennyy_standart_kontsevaya.html)

Sculta IFC readback verified 40 assemblies across all 13 designations, including the limits of the bridge position. The size 12 draft contains a 56 mm high M10 U-bolt with 24 mm leg spacing, a 50 × 24 × 25 mm bridge and two collar nuts. The geometry uses smooth thread envelopes, a nominal bridge profile without foundry drafts, and simplified edge relief.

The collar-nut hex starts at its own end plane and overlaps the flange before union. All 40 assemblies passed a mesh connectivity check after this correction. The size 12 draft IFC and preview were regenerated from the corrected geometry.

### Item 4.5 continuation. Generate DIN 3015-1 standard-series tube clamp bodies

Use the DIN clamp-half drawings and STAUFF’s standard-series engineering tables for groups 0 through 8. Generate the paired clamp halves for the tabulated outside diameters in the smooth and ribbed configurations, with the offset single mounting bore in group 0 and matched twin mounting bores in the other groups. Use profile-specific heights and split gaps. Verify body dimensions, the clamping saddle and mounting interfaces. Stage one group 3, Ø20 mm profiled representative. [DIN 3015-1:1999-01](https://www.dinmedia.de/en/standard/din-3015-1/5162632), [DIN clamp-half design, Figures 9 and 10](https://pdfcoffee.com/din-en-iso-3015-1tubing-clamp-pdf-free.html), [STAUFF engineering drawings and dimensional tables](https://cdn-assets.stauff.com/pdfcatalogs/en/STAUFF-Catalogue-1-STAUFF-Clamps-English.pdf#page=14)

Sculta IFC readback verified 106 clamp pairs across the 96 tabulated group, diameter and surface combinations and alternate mounting bores. The group 3 draft fits a Ø20 mm tube, with 33 mm mounting centres, a 0.6 mm split and 50 × 30 × 36 mm overall dimensions. The rib geometry and screw seats use nominal modelling dimensions.

### Item 4.5 continuation. Generate DIN 3015-2 heavy-series tube clamp bodies

Use the STAUFF heavy-series engineering tables for the polymer clamp bodies in DIN groups 1 through 10. Generate profiled bodies across all groups and smooth bodies for the four groups with a published smooth geometry schedule. Reuse the paired half geometry with the heavy series’ width, height, split gap and bolt spacing. Verify the complete diameter schedule, mounting bore and body envelope. Stage one group 5, Ø76.1 mm profiled body pair. [DIN 3015-2:1999-01](https://www.dinmedia.de/en/standard/din-3015-2/5162630), [Heavy-series engineering drawings and dimensional tables](https://cdn-assets.stauff.com/pdfcatalogs/en/STAUFF-Catalogue-1-STAUFF-Clamps-English.pdf#page=38)

Sculta IFC readback verified 131 clamp pairs across 78 profiled and 42 smooth group and diameter combinations, ten alternate mounting bore cases and the staged sample. The group 5 draft fits Ø76.1 mm tube with 122 mm mounting centres, a 2 mm split and a 154 × 60 × 120 mm envelope. The 96 standard-series scripts and receipts reproduced exactly after sharing the paired body geometry.

### Item 4.5 continuation. Generate DIN 3015-3 twin-series tube clamp bodies

Use the twin-series drawing for the fixed saddle centre spacing and the central vertical mounting bore. Generate profiled and smooth bodies in DIN groups 1 through 5 with two equal saddles by default. Allow mixed diameters from the same group, as described in the engineering catalogue. Verify both saddle axes, the fitted diameter pair, the centre bore and the split gap. Stage one group 3, Ø20 + Ø20 mm profiled body pair. [DIN 3015-3:1999-01](https://www.dinmedia.de/en/standard/din-3015-3/5162623), [Twin-series engineering drawing and table](https://cdn-assets.stauff.com/pdfcatalogs/en/STAUFF-Catalogue-1-STAUFF-Clamps-English.pdf#page=60)

Sculta IFC readback verified 72 pairs across 56 tabulated equal-diameter and surface combinations, plus mixed-diameter and alternate mounting bore cases. The group 3 draft has two Ø20 mm saddles at 36 mm centre spacing and a 67 × 30 × 37 mm envelope. The 216 prior DIN 3015-1 and DIN 3015-2 scripts and receipts reproduced exactly.

### Item 4.5 continuation. Generate DIN 3017-1 Form A worm-drive hose clamps

Use the 2021 dimensional table and Form A drawing for size ranges, four band widths, thickness limits, screw heads and maximum housing dimensions. Generate a band that overlaps according to the selected installed diameter, with separate housing and drive screw. Model the band and screw as envelope geometry with the documented drive head dimensions. Verify the inner diameter at both size limits, the overlap, the band section and the housing and screw envelopes. Stage one 20–32 mm clamp with a 9 mm band. [DIN 3017-1:2021-09](https://www.dinmedia.de/en/standard/din-3017-1/343158292), [Dimensional table](https://www.fasten.it/en/norms/norm/din_3017-1), [Form A outline](https://c.bearingnet.net/fi/norms/421/421_ISAVia_din-3017-1.jpg)

Sculta IFC readback verified 159 clamps across all 46 size-range and band-width combinations, including both dimensional limits and alternate head widths. The 20–32 mm draft uses a Ø26 mm opening, a 9 × 0.75 mm band and a 7 mm slotted hex head. The drive thread and band teeth use smooth envelopes.

### Item 4.5 continuation. Generate ASME B16.3 Class 150 threaded elbows

Use the millimetre series in Table 7.1-1 for equal-size 45° and 90° malleable iron elbows. Use the ASME B1.20.1 gauge-plane pitch diameter and 1:16 taper for selectable minor, pitch or major female thread envelopes. Generate the cast bend, body passage and two reinforced end bands at their tabulated nominal face positions. Check the angle, body bore, wall, band and tapered engagement. Stage one NPS 1 Class 150 90° elbow. [ASME B16.3-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-3-malleable-iron-threaded-fittings-classes-150-300), [Table 7.1-1 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=7), [ASME B1.20.1-2013](https://www.asme.org/codes-standards/find-codes-standards/b1201-pipe-threads-general-purpose-inch), [NPT Table 2](https://law.resource.org/pub/us/cfr/ibr/inc/asme/asme.b01.20.1.2013.pdf#page=17)

Sculta IFC readback verified 146 elbows across 29 size and angle combinations, three NPT envelope modes and the body bore limits. The NPS 1 draft has 38.1 mm centre-to-end dimensions, Ø45 mm bands, a Ø34.3 mm body bore and a 14.7 mm long pitch-diameter taper. Table 7.1-1 displays 35.8 mm alongside 1.01 in for the NPS 3/8 band. The generator follows the printed millimetre series and records the discrepancy in that size row.

### Item 4.5 continuation. Generate ASME B16.3 Class 150 threaded tees and crosses

Use the common Table 7.1-1 dimensions for equal-size tees and crosses. Reuse the Class 150 port dimensional data and selectable tapered NPT envelope. Generate the three-port tee and four-port cross with intersecting internal bores. Verify the number and orientation of the openings, their face dimensions and the shared body intersection. Stage one NPS 1 tee and provide the cross through the form parameter. [ASME B16.3-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-3-malleable-iron-threaded-fittings-classes-150-300), [Table 7.1-1 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=7)

Sculta IFC readback verified 121 junctions across all 15 NPS sizes, both forms, three NPT envelope modes and the lower body bore and wall limits. It checked the port count, each port taper and the connected shell. The NPS 1 tee draft has three Ø45 mm reinforcing bands at 38.1 mm centre-to-end. All 145 prior elbow geometry cases reproduced exactly after sharing the port dimensions.

### Item 4.5 continuation. Generate ASME B16.3 Class 150 cast threaded couplings

Use the Table 7.2.1-3 cast schedule for straight and concentric reducing couplings. Apply the tabulated length of the largest opening to each concentric reduction and the doubled Table 7.3-1 length tolerance. Generate both end bands, outside reinforcing ribs and smooth tapered NPT envelopes. Verify both ends and the concentric passage. Stage one NPS 1 × 3/4 reducing coupling. [ASME B16.3-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-3-malleable-iron-threaded-fittings-classes-150-300), [Table 7.2.1-3 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=19), [Table 7.3-1](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=21)

Sculta IFC readback verified 391 couplings across 12 straight sizes and 66 concentric reductions. It checked the three NPT envelope modes, both length limits, end band dimensions and the concentric passage. The NPS 1 × 3/4 draft is 42.9 mm long, with Ø45 mm and Ø37 mm reinforcing bands.

### Item 4.5 continuation. Generate ASME B16.3 Class 150 cast threaded caps

Use the Table 8.1-1 cast schedule for 15 NPS sizes. Generate the rounded cap and the flat-top option where the table gives its recommended top wall. Provide recessed and plain blind interiors with smooth tapered NPT envelopes and their corresponding B and L2 depths. Apply the tabulated band and rib dimensions. Check the end wall, blind cavity and entrance. Stage one NPS 1 rounded cap. [ASME B16.3-2021](https://www.asme.org/codes-standards/find-codes-standards/b16-3-malleable-iron-threaded-fittings-classes-150-300), [Table 8.1-1 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=22)

Sculta IFC readback verified 145 caps across the 15 rounded sizes, nine flat-top sizes, both blind interiors and three NPT envelope modes. It checked the closed top, blind depth, band and recess geometry. The NPS 1 rounded draft is 29.5 mm high, with a Ø45 mm band, 26.1 mm blind depth and a 14.7 mm tapered entrance.

### Item 4.5 continuation. Generate ASME B16.14 square-head pipe plugs

Use Table 7-1 for all 12 solid sizes and the cored sizes from NPS 1/2. Keep the table’s inch across-flats dimensions and use its millimetre head heights, thread lengths and core wall. Generate a square wrench head with smooth minor, pitch or major external NPT envelopes and the optional blind core. Check the thread taper, head geometry and cored wall. Stage one NPS 1 solid plug. [ASME B16.14-2024](https://www.asme.org/codes-standards/find-codes-standards/b16-14-ferrous-pipe-plugs-bushings-locknuts-pipe-threads), [Table 7-1 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=23), [NPT Table 2](https://law.resource.org/pub/us/cfr/ibr/inc/asme/asme.b01.20.1.2013.pdf#page=17)

Sculta IFC readback verified 85 plugs across 12 solid sizes, nine cored sizes and all three NPT envelope modes. It checked the thread taper, wrench flats and blind core floor in both nominal and extended-height parts. The NPS 1 solid draft has a 13/16 in square, a 12.7 mm head height and a 19.1 mm thread length.

### Item 4.5 continuation. Generate ASME B16.14 bar-head and slotted-head pipe plugs

Use Table 7-2 for NPS 4, 5, 6 and 8. Generate the square lug and circular quadrant patterns with the tabulated lug height and clear gaps, threaded length and nominal core wall. Verify all four lug faces, the cross-slot width and the blind core. Provide both patterns through the generator and retain the square-head pipe plug as the indexed representative for this group of fittings. [ASME B16.14-2024](https://www.asme.org/codes-standards/find-codes-standards/b16-14-ferrous-pipe-plugs-bushings-locknuts-pipe-threads), [Table 7-2 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=24)

Sculta IFC readback verified 32 plugs across both head patterns, four sizes, three thread envelopes and expanded thread, lug and gap dimensions. All 84 prior square-head plug scripts and receipts reproduced exactly after sharing the external NPT taper.

### Item 4.5 continuation. Generate ASME B16.14 countersunk pipe plugs

Use Table 7-3 for the listed square and hex socket sizes, minimum threaded length and blind floor thickness. Apply the shared external NPT taper and generate a flush plug with a blind wrench socket. Verify each supported size and drive combination, the drive depth, and the remaining floor. Provide both socket forms through the generator and retain the existing square-head catalogue representative. [ASME B16.14-2024](https://www.asme.org/codes-standards/find-codes-standards/b16-14-ferrous-pipe-plugs-bushings-locknuts-pipe-threads), [Table 7-3 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=25)

Sculta IFC readback verified 64 plugs across all 16 listed size and drive combinations, the three external NPT envelope modes and alternate thread lengths and socket depths. The checks measured the tapered envelope, wrench flats and blind socket floor.

### Item 4.5 continuation. Generate ASME B16.14 reducing pipe bushings

Use the 75 size pairs from Table 7-4 and the published NPT thread dimensions for both openings. Generate the outside- and inside-head forms with hexagon or octagon heads wherever the table supplies the required width. Apply the tabulated female and male engagement lengths and use the nominal core wall where listed. Verify the two concentric openings, thread taper, head height and width. Stage one outside-head NPS 1 × 1/2 bushing. [ASME B16.14-2024](https://www.asme.org/codes-standards/find-codes-standards/b16-14-ferrous-pipe-plugs-bushings-locknuts-pipe-threads), [Table 7-4 and drawings](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=26), [Table 7-4 continuation](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=27)

Sculta IFC readback verified 301 bushings across all 75 pairs, both wrench head polygons and the three thread-envelope modes. The NPS 1 × 1/2 draft has a 36.1 mm hexagon, a 6.4 mm head height and NPT envelopes with 19.1 mm external and 10.9 mm internal thread lengths.

### Item 4.5 continuation. Generate ASME B16.14 straight-thread pipe locknuts

Use the 13 NPS sizes from Table 7-5 and the straight NPSL internal diameters from ASME B1.20.1 Table 7. Generate the polygon and packing recess, including the cast-iron and bar-stock width schedules where listed and the NPS 4 octagon option. Verify the constant bore, packing recess, total thickness and wrench flats. Stage one NPS 1 hexagon locknut. [ASME B16.14-2024](https://www.asme.org/codes-standards/find-codes-standards/b16-14-ferrous-pipe-plugs-bushings-locknuts-pipe-threads), [Table 7-5 and drawing](https://www.bmicanada.com/products/bmi_crn_malleable_jinan-bmi.pdf#page=29), [NPSL Table 7](https://law.resource.org/pub/us/cfr/ibr/inc/asme/asme.b01.20.1.2013.pdf#page=26)

Sculta IFC readback verified 77 locknuts across the 13 sizes, four NPSL envelope selections, the hexagon and octagon options and the listed material and stock widths. The NPS 1 draft measures 44.5 mm across flats and 9.7 mm thick, with a Ø38.1 × 1.5 mm packing recess.
