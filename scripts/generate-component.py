#!/usr/bin/env python3
"""Generate a standard component from a reviewed dimension file using Sculta IFC."""

import argparse
from bisect import bisect_left
import json
import math
import os
from pathlib import Path
import re
import resource
import shutil
import subprocess
import tempfile


MIN_FREE_BYTES = 20_000_000_000
EXPORT_LIMIT_BYTES = 32 * 1024 * 1024
SCREW_STANDARD = "ISO 4017:2022"
SOCKET_SCREW_STANDARD = "ISO 4762:2004"
COUNTERSUNK_STANDARD = "ISO 10642:2019"
CURRENT_COUNTERSUNK_STANDARD = "ISO 10642:2026"
BUTTON_STANDARD = "ISO 7380-1:2022"
PAN_STANDARD = "ISO 7045:2011"
SLOTTED_PAN_STANDARD = "ISO 1580:2011"
HEXALOBULAR_PAN_STANDARD = "ISO 14583:2011"
SET_SCREW_STANDARD = "ISO 4026:2003"
CONE_SET_SCREW_STANDARD = "ISO 4027:2003"
DOG_SET_SCREW_STANDARD = "ISO 4028:2003"
CUP_SET_SCREW_STANDARD = "ISO 4029:2003"
ROD_STANDARD = "DIN 976-1:2016-09"
STUD_STANDARD = "DIN 938:2012-12"
BOLT_STANDARD = "ISO 4014:2022"
NUT_STANDARD = "ISO 4032:2023"
FLANGE_NUT_STANDARD = "ISO 4161:2012"
CASTLE_NUT_STANDARD = "DIN 935-1:2013-08"
LOCK_NUT_STANDARD = "ISO 10511:2025"
WASHER_STANDARD = "ISO 7089:2000"
LARGE_WASHER_STANDARD = "ISO 7093-1:2000"
CLEVIS_WASHER_STANDARD = "ISO 8738:1986"
HEADLESS_CLEVIS_PIN_STANDARD = "ISO 2340:1986"
TAB_WASHER_STANDARD = "DIN 93:1974-07"
INCH_BOLT_STANDARD = "ASME B18.2.1-2012"
INCH_NUT_STANDARD = "ASME B18.2.2-2022"
INCH_WASHER_STANDARD = "ASME B18.21.1-2009"
HARDENED_WASHER_STANDARD = "ASTM F436/F436M-24"
DIRECT_TENSION_INDICATOR_STANDARD = "EN 14399-9:2018"
O_RING_STANDARD = "ISO 3601-1:2012"
RADIAL_SHAFT_SEAL_SERIES = "SKF HMS5 and HMSA10"
ROLLER_CHAIN_SERIES = "ISO 606:2015 SKF B-series roller chains"
ANSI_CHAIN_SERIES = "ISO 606:2015 SKF ANSI-series roller and bush chains"
V_BELT_PULLEY_STANDARD = "ISO 4183:1995"
V_RIBBED_PULLEY_STANDARD = "ISO 9982:2021"
OPEN_TIMING_BELT_STANDARD = "ISO 17396:2024 open-ended timing belts"
PROFILE_G_BELT_STANDARD = "ISO 13050:2022 profile G endless synchronous belts"
PROFILE_G_PULLEY_STANDARD = "ISO 13050:2022 profile G synchronous pulleys"
PROFILE_H_BELT_STANDARD = "ISO 13050:2022 profile H endless synchronous belts"
IMPERIAL_TIMING_BELT_STANDARD = "ISO 19347:2015 imperial-pitch trapezoidal synchronous belts"
IMPERIAL_TIMING_PULLEY_STANDARD = "ISO 19347:2015 imperial-pitch synchronous pulleys"
SPUR_GEAR_STANDARD = "ISO 53:1998 and ISO 54:1996 external spur gears"
STRAIGHT_GEAR_RACK_STANDARD = "ISO 53:1998 and ISO 54:1996 straight gear racks"
CASTOR_PLATE_STANDARD = "ISO 22883:2004 castor top plates"
HIGHER_SPEED_CASTOR_PLATE_STANDARD = "ISO 22884:2004 castor top plates"
CASTOR_STEM_STANDARD = "ISO 22883:2004 solid castor stems"
CASTOR_WHEEL_STANDARD = "ISO 22884:2004 industrial castor wheels"
PLATE_FLANGE_STANDARD = "EN 1092-1:2018 Type 01"
WELDING_NECK_FLANGE_STANDARD = "ASME B16.5-2025 welding neck flanges"
SLIP_ON_FLANGE_STANDARD = "ASME B16.5-2025 slip-on welding flanges"
SOCKET_WELD_FLANGE_STANDARD = "ASME B16.5-2025 socket-welding flanges"
LAPPED_JOINT_FLANGE_STANDARD = "ASME B16.5-2025 lapped joint flanges"
TYPE_R_GASKET_STANDARD = "ASME B16.20-2023 Type R ring-joint gaskets"
TYPE_RX_GASKET_STANDARD = "ASME B16.20-2023 Type RX ring-joint gaskets"
TYPE_BX_GASKET_STANDARD = "ASME B16.20-2023 Type BX ring-joint gaskets"
SPIRAL_WOUND_GASKET_STANDARDS = (
    "ASME B16.20-2023 spiral-wound gaskets for ASME B16.5 flanges",
    "ASME B16.20-2023 spiral-wound gaskets for ASME B16.47 flanges",
)
GROOVED_METAL_GASKET_STANDARDS = (
    "ASME B16.20-2023 grooved metal gaskets for ASME B16.5 flanges",
    "ASME B16.20-2023 grooved metal gaskets for ASME B16.47 flanges",
)
BLIND_FLANGE_STANDARD = "EN 1092-1:2018 Type 05"
FLAT_GASKET_SERIES = "EN 1514-1 KLINGER Information 70.1.1 Type IBC"
FULL_FACE_GASKET_SERIES = "EN 1514-1 Garlock and KWO Form FF"
TONGUE_GROOVE_GASKET_SERIES = "EN 1514-1:1997 Garlock Form TG"
SPIGOT_RECESS_GASKET_SERIES = "EN 1514-1:1997 Type SR"
LONG_RADIUS_ELBOW_STANDARD = "ASME B16.9-2024 Table 6.1-1"
SHORT_RADIUS_ELBOW_STANDARD = "ASME B16.9-2024 Table 6.1-4"
THREE_D_RADIUS_ELBOW_STANDARD = "ASME B16.9-2024 Table 6.1-6"
LONG_RADIUS_RETURN_STANDARD = "ASME B16.9-2024 Table 6.1-3"
SHORT_RADIUS_RETURN_STANDARD = "ASME B16.9-2024 Table 6.1-5"
STRAIGHT_TEE_STANDARD = "ASME B16.9-2024 Table 6.1-7 Straight Tee"
STRAIGHT_CROSS_STANDARD = "ASME B16.9-2024 Table 6.1-7 Straight Cross"
REDUCING_TEE_STANDARD = "ASME B16.9-2024 Table 6.1-8 Reducing Outlet Tee"
BUTT_WELD_REDUCER_STANDARD = "ASME B16.9-2024 Table 6.1-11"
BUTT_WELD_CAP_STANDARD = "ASME B16.9-2024 Table 6.1-10"
LAP_JOINT_STUB_END_STANDARD = "ASME B16.9-2024 Table 6.1-9 lap joint stub ends"
SOCKET_WELD_COUPLING_STANDARD = "ASME B16.11-2021 Table 6.1-2 couplings"
SOCKET_WELD_CAP_STANDARD = "ASME B16.11-2021 Table 6.1-2 caps"
SOCKET_WELD_ELBOW_STANDARD = "ASME B16.11-2021 Table 6.1-1 elbows"
MALLEABLE_THREADED_ELBOW_STANDARD = "ASME B16.3-2021 Class 150"
SQUARE_PIPE_PLUG_STANDARD = "ASME B16.14-2024 Table 7-1"
LUG_PIPE_PLUG_STANDARD = "ASME B16.14-2024 Table 7-2"
COUNTERSUNK_PIPE_PLUG_STANDARD = "ASME B16.14-2024 Table 7-3"
REDUCING_PIPE_BUSHING_STANDARD = "ASME B16.14-2024 Table 7-4"
PIPE_LOCKNUT_STANDARD = "ASME B16.14-2024 Table 7-5"
SOCKET_WELD_TEE_STANDARD = "ASME B16.11-2021 Table 6.1-1 tees"
SOCKET_WELD_CROSS_STANDARD = "ASME B16.11-2021 Table 6.1-1 crosses"
DOWEL_PIN_STANDARD = "ISO 8734:1997"
UNHARDENED_PIN_STANDARD = "ISO 2338:1997"
TAPPED_DOWEL_PIN_STANDARD = "ISO 8735:1997"
UNHARDENED_TAPPED_PIN_STANDARD = "ISO 8733:1997"
TAPPED_TAPER_PIN_STANDARD = "ISO 8736:1986"
EXTERNAL_THREAD_TAPER_PIN_STANDARD = "ISO 8737:1986"
TAPPED_PIN_STANDARDS = (TAPPED_DOWEL_PIN_STANDARD, TAPPED_TAPER_PIN_STANDARD, UNHARDENED_TAPPED_PIN_STANDARD)
TAPER_PIN_STANDARD = "ISO 2339:1986"
CLEVIS_PIN_STANDARD = "ISO 2341:1986"
SLOTTED_PIN_STANDARD = "ISO 8752:2009"
LIGHT_SLOTTED_PIN_STANDARD = "ISO 13337:2009"
COILED_PIN_STANDARD = "ISO 8750:2007"
HEAVY_COILED_PIN_STANDARD = "ISO 8748:2007"
LIGHT_COILED_PIN_STANDARD = "ISO 8751:2007"
COILED_PIN_STANDARDS = (COILED_PIN_STANDARD, HEAVY_COILED_PIN_STANDARD, LIGHT_COILED_PIN_STANDARD)
PARALLEL_GROOVED_PIN_STANDARD = "ISO 8740:1997"
TAPER_GROOVED_PIN_STANDARD = "ISO 8744:1997"
HALF_TAPER_GROOVED_PIN_STANDARD = "ISO 8745:1997"
REVERSE_TAPER_GROOVED_PIN_STANDARD = "ISO 8741:1997"
CENTRE_GROOVED_PIN_STANDARD = "ISO 8742:1997"
HALF_CENTRE_GROOVED_PIN_STANDARD = "ISO 8743:1997"
ROUND_HEAD_GROOVED_PIN_STANDARD = "ISO 8746:1997"
COUNTERSUNK_HEAD_GROOVED_PIN_STANDARD = "ISO 8747:1997"
HEADED_GROOVED_PIN_STANDARDS = (ROUND_HEAD_GROOVED_PIN_STANDARD, COUNTERSUNK_HEAD_GROOVED_PIN_STANDARD)
CENTRE_GROOVED_PIN_STANDARDS = (CENTRE_GROOVED_PIN_STANDARD, HALF_CENTRE_GROOVED_PIN_STANDARD)
TAPER_GROOVED_PIN_STANDARDS = (TAPER_GROOVED_PIN_STANDARD, HALF_TAPER_GROOVED_PIN_STANDARD,
                              REVERSE_TAPER_GROOVED_PIN_STANDARD)
SPLIT_PIN_STANDARD = "ISO 1234:1997"
PARALLEL_KEY_STANDARD = "DIN 6885-1:2021-11"
WOODRUFF_KEY_STANDARD = "DIN 6888:2022-03"
EXTERNAL_RING_STANDARD = "DIN 471:2011-04"
INTERNAL_RING_STANDARD = "DIN 472:2017-06"
E_CLIP_STANDARD = "DIN 6799:2026-05"
SHAFT_WIRE_RING_STANDARD = "DIN 9925:2019-12"
BORE_WIRE_RING_STANDARD = "DIN 9926:2019-12"
TIMBER_RING_STANDARD = "EN 912:2011"
BEARING_BALL_STANDARD = "ISO 3290-1:2014"
CYLINDRICAL_ROLLER_STANDARD = "ISO 12297-1:2021"
NEEDLE_ROLLER_STANDARD = "ISO 3096:2018"
TAPERED_ROLLER_SERIES = "QIBR tapered rollers"
RADIAL_BEARING_STANDARD = "ISO 15:2017"
THRUST_BEARING_STANDARD = "ISO 104:2015"
TAPERED_BEARING_STANDARD = "ISO 355:2019"
NEEDLE_BEARING_STANDARD = "ISO 1206:2023"
BEARING_STANDARDS = (RADIAL_BEARING_STANDARD, THRUST_BEARING_STANDARD,
                     TAPERED_BEARING_STANDARD, NEEDLE_BEARING_STANDARD)
BEARING_LOCKNUT_STANDARD = "DIN 981:2009-06"
CLIP_LOCKNUT_STANDARD = "GOST 8530-90"
BEARING_LOCKWASHER_STANDARD = "DIN 5406:2011-04"
WRAPPED_BUSH_STANDARD = "ISO 3547-1:2018"
TRACK_ROLLER_SERIES = "Schaeffler LR NPPU"
LINEAR_BUSH_SERIES = "THK LM UU"
OPEN_LINEAR_BUSH_SERIES = "SKF LBCF A"
EWELLIX_OPEN_LINEAR_BUSH_SERIES = "Ewellix LBCF"
FLANGED_LINEAR_BUSH_SERIES = "SAMICK LMF UU"
SPHERICAL_PLAIN_SERIES = "SKF GE ES"
FEMALE_ROD_END_SERIES = "SKF SI ES"
MALE_ROD_END_SERIES = "SKF SA ES"
SHAFT_COLLAR_SERIES = "Ganter GN 705 A"
CLAMP_COLLAR_SERIES = "Ganter GN 706.2 ST"
SPLIT_CLAMP_COLLAR_SERIES = "Ganter GN 707.2 ST"
SPHERICAL_RADIAL_CLEARANCE_MM = 0.02
GUIDE_RAIL_SERIES = "HIWIN HG R"
GUIDE_BLOCK_SERIES = "HIWIN HGW CC"
ROUND_BAR_STANDARD = "EN 10060:2003"
SQUARE_BAR_STANDARD = "EN 10059:2003"
HEX_BAR_STANDARD = "EN 10061:2003"
FLAT_BAR_STANDARD = "EN 10058:2018"
BAR_STANDARDS = (ROUND_BAR_STANDARD, SQUARE_BAR_STANDARD, HEX_BAR_STANDARD, FLAT_BAR_STANDARD)
STEEL_TUBE_STANDARD = "EN 10210-2:2019"
COLD_FORMED_TUBE_STANDARD = "EN 10219-2:2019"
STEEL_ANGLE_STANDARD = "EN 10056-1:2017"
STEEL_TEE_STANDARD = "EN 10055:1995"
STEEL_BEAM_STANDARD = "EN 10365:2017"
OPEN_STEEL_STANDARDS = (STEEL_ANGLE_STANDARD, STEEL_TEE_STANDARD, STEEL_BEAM_STANDARD)
ALIPLAST_SERIES = "Aliplast standard profiles 2021"
T_SLOT_SERIES = "Alufab TS20-20M fit"
ALUFAB_METRIC_T_SLOT_SERIES = "Alufab metric T-slot fit"
SOLID_TIMBER_STANDARD = "EN 336:2013"
SAWN_SOFTWOOD_STANDARD = "EN 1313-1:2010"
GLULAM_STANDARD = "EN 14080:2013"
LVL_STANDARD = "EN 14374:2004 Metsä Kerto LVL S-beam"
CLT_PANEL_SERIES = "KLH CLT ETA-06/0138 Standard Panel Types"
LVL_PANEL_SERIES = "EN 14374:2004 Metsä Kerto LVL Q-panel"
WIRE_NAIL_STANDARD = "EN 10230-1:1999"
RING_NAIL_SERIES = "Simpson CNA, ETA-04/0013"
STAPLE_SERIES = "BeA/KMR, ETA-15/0860"
COACH_SCREW_STANDARD = "DIN 571:2016-12"
LIFTING_EYE_BOLT_STANDARD = "DIN 580:2024-05"
LIFTING_EYE_NUT_STANDARD = "DIN 582:2024-05"
FORGED_EYE_BOLT_STANDARD = "ISO 3266:2010 + Amd 1:2015"
SHACKLE_STANDARD = "ISO 2415:2022"
WIRE_ROPE_THIMBLE_STANDARD = "EN 13411-1:2002+A1:2008"
SOLID_THIMBLE_STANDARD = "EN 13411-9:2021"
OVAL_WIRE_ROPE_FERRULE_STANDARD = "EN 13411-3:2022 Annex A"
WIRE_ROPE_GRIP_DESIGN_1_STANDARD = "EN 13411-5:2003+A1:2008 Annex A"
STANDARD_TUBE_CLAMP_BODY_STANDARD = "DIN 3015-1:1999-01"
HEAVY_TUBE_CLAMP_BODY_STANDARD = "DIN 3015-2:1999-01"
TWIN_TUBE_CLAMP_BODY_STANDARD = "DIN 3015-3:1999-01"
WORM_HOSE_CLAMP_STANDARD = "DIN 3017-1:2021-09 Form A"
OPEN_TURNBUCKLE_STANDARD = "DIN 1480:2005-09"
CLOSED_TURNBUCKLE_STANDARD = "DIN 1478:2005-09"
HEX_TURNBUCKLE_STANDARD = "DIN 1479:2005-09"
TURNBUCKLE_STUD_STANDARD = "DIN 34828:2026-08"
WOOD_SCREW_SERIES = "SPAX-S, ETA-12/0114 Annex A1 (2024)"
ANCHOR_ROD_STANDARD = "ASTM F1554-20"
SHEAR_STUD_STANDARD = "ISO 13918:2017 SD1"
PARTIAL_ARC_STUD_STANDARD = "ISO 13918:2017 Type PD"
FULL_ARC_STUD_STANDARD = "ISO 13918:2017 Type FD"
VIRTUAL_FULL_ARC_STUD_STANDARD = "ISO 13918:2017 Type MD"
REDUCED_ARC_STUD_STANDARD = "ISO 13918:2017 Type RD"
PLAIN_ARC_STUD_STANDARD = "ISO 13918:2017 Type UD"
INTERNAL_ARC_STUD_STANDARD = "ISO 13918:2017 Type ID"
BENT_REBAR_STANDARD = "BS 8666:2020 shape 21"
L_REBAR_STANDARD = "BS 8666:2020 shape 11"
WELDED_FABRIC_SERIES = "BS 4483:2025 CARES preferred stock fabric"
DIN_RAIL_SERIES = "IEC 60715:2017 TH 35 steel mounting rails"
IEC_TOP_HAT_RAIL_SERIES = "IEC 60715:2017 Annex A top-hat steel mounting rails"
C_SECTION_RAIL_SERIES = "IEC 60715:2017 C-section steel mounting rails"
G_SECTION_RAIL_SERIES = "IEC 60715:2017 G-section steel mounting rails"
DRYWALL_STUD_SERIES = "EN 14195:2014 MFO CW cold-formed drywall studs"
DRYWALL_TRACK_SERIES = "EN 14195:2014 MFO UW cold-formed drywall tracks"
DOOR_JAMB_SERIES = "EN 10162:2003 MFO UA cold-formed door jambs"
CD_CEILING_SERIES = "EN 13964:2014 MFO CD ceiling channels"
UD_CEILING_SERIES = "EN 13964:2014 MFO UD ceiling channels"
DRYWALL_HAT_SERIES = "EN 14195:2014 MFO drywall hat profiles"
DIE_SPRING_STANDARDS = (
    "ISO 10243:2019 light die springs, Table 2",
    "ISO 10243:2019 medium die springs, Table 3",
    "ISO 10243:2019 strong die springs, Table 4",
    "ISO 10243:2019 extra-strong die springs, Table 5",
)
PILLOW_BLOCK_SERIES = "SKF 13728 EN SY and SYJ metric cast pillow-block units"
SQUARE_FLANGED_BEARING_SERIES = "SKF 13728 EN FY and FYJ metric cast square-flanged units"
OVAL_FLANGED_BEARING_SERIES = "SKF 13728 EN FYTB and FYTJ metric cast oval-flanged units"
ROUND_FLANGED_BEARING_SERIES = "SKF 13728 EN FYC metric cast round-flanged units"
MOUNTED_INSERT_SEAT_CLEARANCE_MM = 0.05
HV_ASSEMBLY_STANDARD = "EN 14399-4:2015"
HR_ASSEMBLY_STANDARD = "EN 14399-3:2015"
HR_COUNTERSUNK_STANDARD = "EN 14399-7:2018"
HV_FIT_BOLT_STANDARD = "EN 14399-8:2018"
HRC_BOLT_STANDARD = "EN 14399-10:2018"
REBAR_STANDARD = "BS 4449:2005+A3:2016"
UNIVERSAL_RIVET_DRAWING = "MS20470H"
FLUSH_RIVET_DRAWING = "MS20426L"
BLIND_RIVET_SERIES = "CherryMAX CA-1011"
OPEN_BLIND_RIVET_STANDARD = "ISO 15977:2002"
COUNTERSUNK_BLIND_RIVET_STANDARD = "ISO 15978:2002"
STEEL_OPEN_BLIND_RIVET_STANDARD = "ISO 15979:2002"
STEEL_COUNTERSUNK_BLIND_RIVET_STANDARD = "ISO 15980:2002"
CLOSED_BLIND_RIVET_STANDARD = "ISO 15973:2000"
COUNTERSUNK_CLOSED_BLIND_RIVET_STANDARD = "ISO 15974:2000"
ALUMINIUM_CLOSED_BLIND_RIVET_STANDARD = "ISO 15975:2002"
AIRFRAME_BOLT_SERIES = "NASM3THRU20 AN3 undrilled"
CLOSE_BOLT_DRAWING = "NAS6203THRU6220 Rev 10"
AIRCRAFT_SCREW_DRAWING = "MS27039F"
FLUSH_AIRCRAFT_SCREW_DRAWING = "MS24693K"
PRECISION_DOWEL_DRAWING = "MS16555C"
AIRCRAFT_WASHER_STANDARD = "NAS1149"
COUNTERSUNK_WASHER_DRAWING = "MS20002E"
SPRING_WASHER_DRAWING = "MS35338L"
CONICAL_WASHER_STANDARD = "DIN 6796:2009-08"
DISC_SPRING_STANDARD = "DIN EN 16983:2017-09"
INTERNAL_TOOTH_WASHER_DRAWING = "MS35333K"
EXTERNAL_TOOTH_WASHER_DRAWING = "MS35335H"
DUAL_TOOTH_WASHER_DRAWING = "MS45904C"
TOOTH_WASHER_STANDARDS = (INTERNAL_TOOTH_WASHER_DRAWING, EXTERNAL_TOOTH_WASHER_DRAWING, DUAL_TOOTH_WASHER_DRAWING)
AIRCRAFT_LOCKNUT_DRAWING = "MS21042M"
NUTPLATE_DRAWING = "MS21047F"
CORNER_NUTPLATE_DRAWING = "MS21055G"
REDUCED_NUTPLATE_DRAWING = "MS21069G"
KEY_LOCKED_INSERT_DRAWING = "MS51830G"
HEAVY_KEY_LOCKED_INSERT_DRAWING = "MS51831H"
EXTRA_HEAVY_KEY_LOCKED_INSERT_DRAWING = "MS51832E"
HELICAL_INSERT_DRAWING = "MS21208B"
LOCKING_HELICAL_INSERT_DRAWING = "MS21209E"
HELICAL_INSERT_DRAWINGS = (HELICAL_INSERT_DRAWING, LOCKING_HELICAL_INSERT_DRAWING)
LOCKING_HELICAL_FINISHES = {"": "Bare, dyed red", "L": "Dry-film lubricant", "P": "Cadmium plated"}
KEY_LOCKED_INSERT_DRAWINGS = (
    KEY_LOCKED_INSERT_DRAWING, HEAVY_KEY_LOCKED_INSERT_DRAWING, EXTRA_HEAVY_KEY_LOCKED_INSERT_DRAWING
)
KEY_LOCKED_INSERT_MATERIALS = {
    "-": ("CRES 303 or 303SE", "Passivated"),
    "CA": ("CRES A286", "Passivated"),
    "A": ("Alloy steel 4140 or 8740", "Cadmium plated, legacy designation"),
    "QX": ("Alloy steel 4140 or 8740", "Zinc-nickel plated"),
}
KEY_LOCKED_INSERT_LOCKS = {"": None, "L": "Aerospace", "LM": "Non-aerospace"}
FLOATING_NUTPLATE_DRAWING = "MS21075H"
ONE_LUG_FLOATING_NUTPLATE_DRAWING = "MS21061G"
MM_PER_INCH = 25.4
SOCKET_STANDARDS = (SOCKET_SCREW_STANDARD, COUNTERSUNK_STANDARD, BUTTON_STANDARD)
HEADLESS_COMMANDS = ("flat-point-set-screw", "cone-point-set-screw", "dog-point-set-screw",
                     "cup-point-set-screw", "threaded-rod", "double-end-stud")
HEADED_COMMANDS = ("hex-screw", "hex-bolt", "socket-cap-screw", "countersunk-screw", "button-screw",
                   "cross-pan-screw", "slotted-pan-screw", "hexalobular-pan-screw")
PAN_HEADS = (PAN_STANDARD, SLOTTED_PAN_STANDARD, HEXALOBULAR_PAN_STANDARD)
PIN_COMMANDS = ("parallel-dowel-pin", "unhardened-parallel-pin", "tapped-dowel-pin", "unhardened-tapped-dowel-pin",
                "tapped-taper-pin", "external-thread-taper-pin",
                "taper-pin", "clevis-pin", "headless-clevis-pin", "slotted-spring-pin", "light-slotted-spring-pin",
                "coiled-spring-pin", "parallel-grooved-pin", "taper-grooved-pin",
                "centre-grooved-pin", "round-head-grooved-pin", "countersunk-head-grooved-pin", "split-pin")
ROLLER_COMMANDS = ("cylindrical-roller", "needle-roller", "tapered-roller")
LENGTH_COMMANDS = HEADED_COMMANDS + HEADLESS_COMMANDS + PIN_COMMANDS + ROLLER_COMMANDS + (
    "parallel-key", "guide-rail", "steel-bar", "steel-tube", "steel-open-section",
    "aluminium-bar", "aluminium-tube", "aluminium-open-section", "aluminium-t-slot", "timber-section", "nail", "staple",
    "wood-screw", "shear-stud",
)


def positive_number(value, label):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{label} must be a positive finite number")
    return value


def positive_mm(value, label):
    return positive_number(value, f"{label} (mm)")


def sourced_row(dimensions, standard, size):
    if dimensions["standard"] != standard:
        raise ValueError(f"Expected dimension data for {standard}")
    if size not in dimensions["sizes"]:
        raise ValueError(f"Unsupported designation: {size}")
    row = dimensions["sizes"][size]
    if not isinstance(row["source"], str) or not row["source"].strip():
        raise ValueError(f"{size} requires a dimension source")
    result = {"standard": standard, "size": size, "source": row["source"]}
    if "source_url" in row:
        result["source_url"] = row["source_url"]
    return row, result


def dimension_row(dimensions, standard, size, *, metric_thread=True):
    row, result = sourced_row(dimensions, standard, size)
    grade = row.get("grade")
    if metric_thread and standard.startswith("ISO ") and grade not in ("A", "B"):
        raise ValueError(f"{size} requires ISO product grade A or B")
    diameter = positive_mm(row["diameter_mm"], "Thread diameter")
    if metric_thread and standard.startswith("ISO ") and size != f"M{diameter:g}":
        raise ValueError(f"Thread diameter {diameter:g} mm does not match {size}")
    return row, {**result, "grade": grade, "diameter_mm": diameter}


def button_profile(radius, top_radius, height, arc_radius):
    run = radius - top_radius
    chord = math.hypot(run, height)
    if run <= 0 or chord >= 2 * arc_radius:
        raise ValueError("The button head radius cannot connect the top land and bearing edge")
    offset = math.sqrt(arc_radius ** 2 - (chord / 2) ** 2) / chord
    center_r = (radius + top_radius) / 2 - height * offset
    center_z = -height / 2 + run * offset
    if center_r >= top_radius or center_z < 0:
        raise ValueError("The specified button head profile must widen toward the bearing plane")
    profile = [(top_radius, -height)]
    for step in range(1, 16):
        z = -height * (16 - step) / 16
        r = center_r + math.sqrt(arc_radius ** 2 - (z - center_z) ** 2)
        profile.append((r, z))
    profile.append((radius, 0))
    return profile


def check_length(row, size, length, units):
    allowed_lengths = [positive_number(item, f"Allowed length ({units})")
                       for item in row[f"lengths_{units}"]]
    if length not in allowed_lengths:
        raise ValueError(f"Length {length:g} {units} is unsupported for {size}; allowed: {allowed_lengths}")


def round_pan_profile(diameter, crown, height):
    radius = diameter / 2
    if radius >= crown:
        raise ValueError("The crown radius must exceed the head radius")
    side_z = -height + crown - math.sqrt(crown ** 2 - radius ** 2)
    if side_z >= 0:
        raise ValueError("The crown must fit within the head height")
    profile = []
    for step in range(1, 25):
        r = radius * step / 24
        z = -height + crown - math.sqrt(crown ** 2 - r ** 2)
        profile.append((r, z))
    profile.insert(0, (0, -height))
    profile.append((radius, 0))
    return profile


def cross_outline(half_span, half_width):
    a, b = half_span, half_width
    return [(-b, -a), (b, -a), (b, -b), (a, -b), (a, b), (b, b),
            (b, a), (-b, a), (-b, b), (-a, b), (-a, -b), (-b, -b)]


def pan_head(row, height, shaft_profile=()):
    diameter = positive_mm(row["head_diameter_mm"], "Head diameter")
    crown = positive_mm(row["crown_radius_mm"], "Crown radius")
    span = positive_mm(row["recess_span_mm"], "Recess span")
    width = positive_mm(row["recess_width_mm"], "Recess arm width")
    depth = positive_mm(row["recess_depth_mm"], "Simplified cavity depth")
    drive = row["recess_type"]
    if drive not in ("H", "Z"):
        raise ValueError("Expected type H or Z cross recess")
    if not width < span < diameter or depth >= height:
        raise ValueError("The recess must fit within the pan head")
    profile = round_pan_profile(diameter, crown, height)
    profile.extend(shaft_profile)

    # A tapered cross is a CAD representation of the drive. The standard
    # specifies penetration using a gauge, which is a separate measurement.
    mouth = cross_outline(span / 2, width / 2)
    floor = cross_outline(span / 4, width / 4)
    cavity = [(-height - 1, mouth), (-height + depth, floor)]
    cut = f" | cut(loft({cavity}))"
    metadata = {
        "head_diameter_mm": diameter, "crown_radius_mm": crown,
        "recess_type": drive, "recess_number": row["recess_number"],
        "recess_span_mm": span, "recess_width_mm": width, "recess_depth_mm": depth,
        "representation": f"Rounded pan head, simplified tapered type {drive} cross and smooth nominal shaft",
    }
    if drive == "Z":
        diagonal_span = positive_mm(row["diagonal_span_mm"], "Secondary cross span")
        diagonal_width = positive_mm(row["diagonal_width_mm"], "Secondary cross width")
        diagonal_depth = positive_mm(row["diagonal_depth_mm"], "Secondary cross depth")
        if not diagonal_width < min(diagonal_span, width) or diagonal_span >= diameter or diagonal_depth >= depth:
            raise ValueError("The secondary cross must fit within the head and be shallower than the main cross")
        diagonal = cross_outline(diagonal_span / 2, diagonal_width / 2)
        cut += f" | cut(extrude2d({diagonal}, {-height - 1}, {-height + diagonal_depth}) | rot(0,0,45))"
        metadata.update(diagonal_span_mm=diagonal_span, diagonal_width_mm=diagonal_width,
                        diagonal_depth_mm=diagonal_depth)
    return f"revolve({profile}, segs=64)", cut, metadata


def slotted_pan_head(row, height):
    diameter = positive_mm(row["head_diameter_mm"], "Head diameter")
    edge_radius = positive_mm(row["edge_radius_mm"], "Head edge radius")
    slot_width = positive_mm(row["slot_width_mm"], "Slot width")
    slot_depth = positive_mm(row["slot_depth_mm"], "Slot depth")
    radius = diameter / 2
    if not slot_width < diameter or edge_radius >= min(radius, height) or slot_depth >= height:
        raise ValueError("The edge radius and slot must fit within the pan head")
    profile = [(radius - edge_radius, -height)]
    for step in range(1, 13):
        angle = math.pi * step / 24
        r = radius - edge_radius + edge_radius * math.sin(angle)
        z = -height + edge_radius * (1 - math.cos(angle))
        profile.append((r, z))
    profile.append((radius, 0))
    return (
        f"revolve({profile}, segs=64)",
        f" | cut(box({2 * diameter}, {slot_width}, {slot_depth + 1}, z0={-height - 1}))",
        {
            "head_diameter_mm": diameter, "edge_radius_mm": edge_radius,
            "slot_width_mm": slot_width, "slot_depth_mm": slot_depth,
            "representation": "Rounded pan head, straight machined slot and smooth nominal shaft",
        },
    )


def hexalobular_profile(outside_diameter, inside_diameter):
    outside_radius = outside_diameter / 2
    inside_radius = inside_diameter / 2
    lobe_radius = 0.1 * outside_diameter
    lobe_center = outside_radius - lobe_radius
    half_sector = math.pi / 6
    projected_center = lobe_center * math.cos(half_sector)
    # Solve external tangency between adjacent lobe and valley circles.
    denominator = 2 * (lobe_radius - inside_radius + projected_center)
    if denominator <= 0 or inside_radius >= outside_radius:
        raise ValueError("Expected distinct hexalobular diameters compatible with tangent arcs")
    valley_radius = (lobe_center ** 2 + inside_radius ** 2 - 2 * projected_center * inside_radius
                     - lobe_radius ** 2) / denominator
    positive_mm(valley_radius, "Valley radius")
    valley_center = inside_radius + valley_radius
    junction = math.atan2(valley_center * math.sin(half_sector),
                          valley_center * math.cos(half_sector) - lobe_center)
    profile = []
    for lobe in range(6):
        direction = lobe * 2 * half_sector
        x = lobe_center * math.cos(direction)
        y = lobe_center * math.sin(direction)
        for step in range(16):
            angle = direction + junction * (step / 8 - 1)
            profile.append((x + lobe_radius * math.cos(angle), y + lobe_radius * math.sin(angle)))
        direction += half_sector
        x = valley_center * math.cos(direction)
        y = valley_center * math.sin(direction)
        for step in range(16):
            angle = direction + math.pi + (junction - half_sector) * (1 - step / 8)
            profile.append((x + valley_radius * math.cos(angle), y + valley_radius * math.sin(angle)))
    return profile


def hexalobular_pan_head(row, height):
    diameter = positive_mm(row["head_diameter_mm"], "Head diameter")
    crown = positive_mm(row["crown_radius_mm"], "Crown radius")
    outside = positive_mm(row["socket_major_mm"], "Socket major diameter")
    inside = positive_mm(row["socket_minor_mm"], "Socket minor diameter")
    depth = positive_mm(row["socket_depth_mm"], "Socket depth from crown apex")
    if outside >= diameter or depth >= height:
        raise ValueError("The hexalobular recess must fit within the pan head")
    profile = round_pan_profile(diameter, crown, height)
    cutter = hexalobular_profile(outside, inside)
    return (
        f"revolve({profile}, segs=64)",
        f" | cut(extrude2d({cutter}, {-height - 1}, {-height + depth}))",
        {
            "head_diameter_mm": diameter, "crown_radius_mm": crown,
            "socket_major_mm": outside, "socket_minor_mm": inside, "socket_depth_mm": depth,
            "socket_number": row["socket_number"],
            "representation": "Rounded pan head, tangent-arc hexalobular recess and smooth nominal shaft",
        },
    )


def current_countersunk_screw(dimensions, size, length, *, fully_threaded=False):
    row, result = dimension_row(dimensions, CURRENT_COUNTERSUNK_STANDARD, size)
    check_length(row, size, length, "mm")
    radius = result["diameter_mm"] / 2
    pitch = row["pitch_mm"]
    rim = row["head_diameter_mm"] / 2
    theoretical_rim = row["theoretical_head_diameter_mm"] / 2
    cone_height = theoretical_rim - radius
    rim_height = theoretical_rim - rim
    fillet = row["minimum_neck_radius_mm"]
    fillet_end = cone_height + fillet * (math.sqrt(2) - 1)
    center_radius = radius + fillet
    profile = [(rim, 0), (rim, rim_height)]
    for segment in range(13):
        angle = math.pi + math.pi / 4 * (1 - segment / 12)
        profile.append((center_radius + fillet * math.cos(angle), fillet_end + fillet * math.sin(angle)))
    partially_threaded = not fully_threaded and length in row["partial_thread_lengths_mm"]
    if partially_threaded:
        thread_start = length - row["reference_thread_length_mm"]
        runout_start = thread_start - 5 * pitch
    else:
        runout_start = fillet_end
        thread_start = fillet_end + pitch
    pitch_radius = radius - 3 * math.sqrt(3) * pitch / 16
    if runout_start > fillet_end:
        profile.append((radius, runout_start))
    tip_chamfer = pitch / 4
    profile.extend(((pitch_radius, thread_start), (pitch_radius, length - tip_chamfer),
                    (pitch_radius - tip_chamfer, length)))
    socket_flats = row["socket_flats_mm"]
    socket_depth = row["socket_depth_mm"]
    socket_radius = socket_flats / math.sqrt(3)
    if not (0 < rim_height < cone_height and
            0 < socket_depth < cone_height and socket_radius < min(rim, theoretical_rim - socket_depth) and
            fillet_end <= runout_start < thread_start < length - tip_chamfer):
        raise ValueError("The head, socket and thread envelope must fit within the screw")
    margin = socket_depth / 4
    script = (f'units("mm")\nfastener = revolve({profile}, segs=64)'
              f' | cut(cyl({socket_radius:.16g}, {socket_depth + margin}, segs=6, z0={-margin}))\n')
    result.update(length_mm=length, pitch_mm=pitch, pitch_diameter_mm=2 * pitch_radius,
                  head_diameter_mm=2 * rim, theoretical_head_diameter_mm=2 * theoretical_rim,
                  head_height_mm=cone_height, rim_height_mm=rim_height, neck_fillet_radius_mm=fillet,
                  countersink_angle_deg=90, socket_depth_mm=socket_depth, socket_flats_mm=socket_flats,
                  partially_threaded=partially_threaded, plain_shank_end_mm=runout_start,
                  thread_start_mm=thread_start, maximum_head_thread_approach_mm=3 * pitch,
                  thread_length_mm=length - thread_start,
                  representation="90-degree head with flat rim, neck fillet, hex recess and smooth pitch-diameter thread envelope",
                  datum="Physical head top Z = 0 mm, tip along +Z")
    return script, result


def headed_fastener(dimensions, size, length, standard):
    row, result = dimension_row(dimensions, standard, size)
    length_in_inches = standard == INCH_BOLT_STANDARD
    check_length(row, size, length, "in" if length_in_inches else "mm")
    designation_length = length
    if length_in_inches:
        length *= MM_PER_INCH
    diameter = result["diameter_mm"]
    pitch = positive_mm(row["pitch_mm"], "Thread pitch")
    if standard == COUNTERSUNK_STANDARD:
        width = positive_mm(row["head_diameter_mm"], "Physical head diameter")
        height = positive_mm((width - diameter) / 2, "90-degree cone height")
    else:
        height = positive_mm(row["head_height_mm"], "Head height")
    top_z = 0 if standard == COUNTERSUNK_STANDARD else -height
    bearing_z = top_z + height
    socket = ""
    if standard in PAN_HEADS:
        build_head = {
            PAN_STANDARD: pan_head, SLOTTED_PAN_STANDARD: slotted_pan_head,
            HEXALOBULAR_PAN_STANDARD: hexalobular_pan_head,
        }[standard]
        head, socket, pan = build_head(row, height)
        width = pan["head_diameter_mm"]
        result.update(pan)
        representation = pan["representation"]
    elif standard in SOCKET_STANDARDS:
        width = positive_mm(row["head_diameter_mm"], "Head diameter")
        radius, segments = width / 2, 64
        socket_flats = positive_mm(row["socket_flats_mm"], "Socket width across flats")
        socket_depth = positive_mm(row["socket_depth_mm"], "Socket depth")
        socket_radius = socket_flats / math.sqrt(3)
        socket_clearance = radius
        if standard == COUNTERSUNK_STANDARD:
            socket_clearance -= socket_depth
        elif standard == BUTTON_STANDARD:
            socket_clearance = positive_mm(row["top_land_diameter_mm"], "Top land diameter") / 2
        if socket_radius >= socket_clearance or socket_depth >= height:
            raise ValueError("The socket must fit within the head")
        socket_margin = socket_depth / 4
        socket = (f" | cut(cyl({socket_radius:.16g}, {socket_depth + socket_margin:.16g}, "
                  f"segs=6, z0={top_z - socket_margin:.16g}))")
        representation = "Cylindrical head with hex recess and smooth nominal shaft"
        result.update(head_diameter_mm=width, socket_flats_mm=socket_flats,
                      socket_depth_mm=socket_depth)
    else:
        width = positive_mm(row["across_flats_mm"], "Head width across flats")
        radius, segments = width / math.sqrt(3), 6
        representation = "Nominal fit envelope with a smooth shaft and straight hex head"
        result["across_flats_mm"] = width
    if diameter >= width:
        raise ValueError("The screw shaft must fit within the head")
    if standard not in PAN_HEADS:
        head = f"cyl({radius:.16g}, {height}, segs={segments}, z0={top_z})"
    if standard == COUNTERSUNK_STANDARD:
        head = f"revolve({[(radius, 0), (diameter / 2, height)]}, segs=64)"
        representation = "90-degree countersunk head with hex recess and smooth nominal shaft"
        result["countersink_angle_deg"] = 90
    elif standard == BUTTON_STANDARD:
        arc_radius = positive_mm(row["dome_radius_mm"], "Dome profile radius")
        profile = button_profile(radius, socket_clearance, height, arc_radius)
        head = f"revolve({profile}, segs=64)"
        representation = "Rounded button head with hex recess, flat top land and smooth nominal shaft"
        result.update(dome_radius_mm=arc_radius, top_land_diameter_mm=2 * socket_clearance)
    overlap = height / 2
    plain_length = positive_mm(length - bearing_z, "Shaft length")
    shank_radius = diameter / 2
    thread = ""
    if standard in (BOLT_STANDARD, INCH_BOLT_STANDARD, HV_ASSEMBLY_STANDARD, HR_ASSEMBLY_STANDARD):
        thread_length = row["thread_length_mm"]
        if isinstance(thread_length, dict):
            thread_length = thread_length[f"{designation_length:g}"]
        threaded_length = positive_mm(thread_length, "Thread length")
        if threaded_length > length or (threaded_length == length and standard != HR_ASSEMBLY_STANDARD):
            raise ValueError("Threaded portion must be shorter than the bolt length")
        plain_length = length - threaded_length
        # Basic 60-degree thread profile. This cylinder represents the pitch diameter.
        pitch_diameter = positive_mm(diameter - 3 * math.sqrt(3) * pitch / 8, "Pitch diameter")
        if plain_length == 0:
            shank_radius = pitch_diameter / 2
            representation = "Straight hex head and fully threaded smooth pitch-diameter envelope"
        else:
            thread_overlap = min(plain_length, threaded_length) / 4
            thread = (f" | union(cyl({pitch_diameter / 2:.16g}, "
                      f"{threaded_length + thread_overlap:.16g}, segs=64, "
                      f"z0={plain_length - thread_overlap:.16g}))")
            representation = "Straight hex head, nominal shank and smooth pitch-diameter threaded portion"
        result.update(thread_length_mm=threaded_length, plain_length_mm=plain_length,
                      pitch_diameter_mm=pitch_diameter)
    shank_length = length if plain_length == 0 else plain_length
    script = (
        'units("mm")\n'
        f"fastener = {head}"
        f" | union(cyl({shank_radius}, {shank_length + overlap}, "
        f"segs=64, z0={bearing_z - overlap}))"
        f"{thread}{socket}\n"
    )
    datum = ("Physical head top Z = 0 mm, tip along +Z" if standard == COUNTERSUNK_STANDARD
             else "Bearing plane Z = 0 mm, tip along +Z")
    result.update(length_mm=length, pitch_mm=pitch, head_height_mm=height,
                  representation=representation, datum=datum)
    return script, result


def socket_set_screw(row, result, length, *, cone_point=False, dog_length=None, cup_angle=None):
    radius = result["diameter_mm"] / 2
    pitch = row["pitch_mm"]
    point_radius = row["point_diameter_mm"] / 2
    flats = row["socket_flats_mm"]
    depth = row["socket_depth_mm"][f"{length:g}"]
    drive_angle = row["drive_chamfer_angle_deg"][f"{length:g}"]
    # Use the basic external root diameter to set the drive-face land.
    drive_radius = radius - 17 * math.sqrt(3) * pitch / 48
    drive_chamfer = (radius - drive_radius) / math.tan(math.radians(drive_angle / 2))
    point_angle = drive_angle if cone_point else 90
    point_chamfer = (radius - point_radius) / math.tan(math.radians(point_angle / 2))
    if point_angle == 90:
        point_chamfer = radius - point_radius
    point_shoulder = length - (dog_length or 0)
    cup_depth = point_radius / math.tan(math.radians(cup_angle / 2)) if cup_angle else 0
    if not (0 < flats / math.sqrt(3) < drive_radius < radius and
            0 < point_radius < radius and
            drive_chamfer < depth < point_shoulder - max(point_chamfer, cup_depth)):
        raise ValueError("The hex socket and end chamfers must fit within the screw body")
    profile = [(drive_radius, 0), (radius, drive_chamfer),
               (radius, point_shoulder - point_chamfer), (point_radius, point_shoulder)]
    if dog_length is not None:
        profile.append((point_radius, length))
        result["dog_length_mm"] = dog_length
    if cup_angle is not None:
        profile.append((0, length - cup_depth))
        result.update(cup_included_angle_deg=cup_angle, cup_depth_mm=cup_depth)
    extension = depth / 4
    script = (f"fastener = revolve({profile}, segs=64)"
              f" | cut(cyl({flats / math.sqrt(3):.16g}, {depth + extension}, "
              f"segs=6, z0={-extension}))")
    result.update(point_diameter_mm=2 * point_radius, drive_face_diameter_mm=2 * drive_radius,
                  drive_chamfer_angle_deg=drive_angle,
                  socket_flats_mm=flats, socket_depth_mm=depth)
    if cone_point:
        result["point_included_angle_deg"] = point_angle
    else:
        result["point_chamfer_deg"] = 45
    return script


def headless_fastener(dimensions, size, length, standard, *, dog_length=None):
    row, result = dimension_row(dimensions, standard, size)
    check_length(row, size, length, "mm")
    radius = result["diameter_mm"] / 2
    pitch = positive_mm(row["pitch_mm"], "Thread pitch")
    script = f"fastener = cyl({radius}, {length}, segs=64, z0=0)"
    representation = "Smooth nominal diameter envelope of a Form A threaded rod"
    datum = "Start face Z = 0 mm, opposite end along +Z"
    if standard == DOG_SET_SCREW_STANDARD:
        short = length <= row["maximum_short_length_mm"]
        lower, upper = row["short_dog_length_mm" if short else "long_dog_length_mm"]
        dog_length = lower if dog_length is None else dog_length
        if not lower <= dog_length <= upper:
            raise ValueError(f"{size} at {length:g} mm requires a dog point from {lower:g} to {upper:g} mm")
        script = socket_set_screw(row, result, length, dog_length=dog_length)
        representation = "Dog-point set screw with cylindrical tip, hex recess and smooth nominal shaft"
        datum = "Hex socket face Z = 0 mm, dog point along +Z"
        result.update(dog_length_range_mm=[lower, upper], short_dog_point=short)
    elif standard == CUP_SET_SCREW_STANDARD:
        script = socket_set_screw(row, result, length, cup_angle=dimensions["cup_included_angle_deg"])
        representation = "Cup-point set screw with conical cup, hex recess and smooth nominal shaft"
        datum = "Hex socket face Z = 0 mm, cup lip along +Z"
    elif standard == CONE_SET_SCREW_STANDARD or (standard == SET_SCREW_STANDARD and "drive_chamfer_angle_deg" in row):
        cone_point = standard == CONE_SET_SCREW_STANDARD
        script = socket_set_screw(row, result, length, cone_point=cone_point)
        name = "Truncated cone-point" if cone_point else "Flat-point"
        representation = f"{name} set screw with chamfered ends, hex recess and smooth nominal shaft"
        datum = "Hex socket face Z = 0 mm, flat point along +Z"
        if cone_point:
            datum = "Hex socket face Z = 0 mm, truncated cone point along +Z"
    elif standard == SET_SCREW_STANDARD:
        point_radius = positive_mm(row["point_diameter_mm"], "Flat point diameter") / 2
        flats = positive_mm(row["socket_flats_mm"], "Socket width across flats")
        depth = positive_mm(row["socket_depth_mm"][f"{length:g}"], "Socket depth")
        angle = positive_number(row["point_angle_deg"][f"{length:g}"], "Point angle (deg)")
        if point_radius >= radius or flats / math.sqrt(3) >= radius or angle >= 180:
            raise ValueError("The point and socket must fit within the screw body")
        taper = (radius - point_radius) / math.tan(math.radians(angle / 2))
        if depth + taper >= length:
            raise ValueError("The socket depth and point taper exceed the available length")
        profile = [(radius, 0), (radius, length - taper), (point_radius, length)]
        extension = depth / 4
        script = (
            f"fastener = revolve({profile}, segs=64)"
            f" | cut(cyl({flats / math.sqrt(3):.16g}, {depth + extension}, "
            f"segs=6, z0={-extension}))"
        )
        representation = "Flat-point set screw with hex recess and smooth nominal shaft"
        result.update(point_diameter_mm=2 * point_radius, point_angle_deg=angle,
                      socket_flats_mm=flats, socket_depth_mm=depth)
    elif standard == STUD_STANDARD:
        metal_end = positive_mm(row["metal_end_mm"], "Stud engagement length")
        nut_end = positive_mm(row["nut_end_mm"][f"{length:g}"], "Nut-end thread length")
        plain = positive_mm(length - nut_end, "Unthreaded shank length")
        thread_radius = positive_mm(radius - 3 * math.sqrt(3) * pitch / 16, "Pitch radius")
        profile = [(thread_radius, -metal_end), (thread_radius, 0), (radius, 0),
                   (radius, plain), (thread_radius, plain), (thread_radius, length)]
        script = f"fastener = revolve({profile}, segs=64)"
        representation = "Double-end stud with smooth pitch-diameter ends and nominal plain shank"
        datum = "Metal-end shoulder Z = 0 mm, nut end along +Z"
        result.update(metal_end_mm=metal_end, nut_end_mm=nut_end, plain_length_mm=plain,
                      overall_length_mm=length + metal_end, pitch_diameter_mm=2 * thread_radius)
    result.update(length_mm=length, pitch_mm=pitch, representation=representation,
                  datum=datum)
    return f'units("mm")\n{script}\n', result


def anchor_rod(dimensions, size, length, projection_thread, embedment_thread, *,
               hook_length=None, inside_bend_radius=None, grade=None, thread_class=None, head_form=None):
    row, result = sourced_row(dimensions, ANCHOR_ROD_STANDARD, size)
    diameter_in = positive_number(row["diameter_in"], "Rod diameter (in)")
    diameter = diameter_in * MM_PER_INCH
    tpi = positive_number(row["threads_per_in"], "Threads per inch")
    total = length * MM_PER_INCH
    bottom = embedment_thread * MM_PER_INCH
    top = projection_thread * MM_PER_INCH
    head = row.get("head")
    if head_form is not None:
        head = dimensions.get("heads", {}).get(f"{diameter_in:g}", {}).get(head_form)
        if head is None:
            raise ValueError(f"{head_form} head dimensions are unavailable for {size}")
    hooked = hook_length is not None or inside_bend_radius is not None
    fully_threaded = not head and not hooked and projection_thread == length and embedment_thread == 0
    if not fully_threaded and projection_thread + embedment_thread >= length:
        raise ValueError("Both threads must leave an unthreaded body shorter than the rod")
    default_grade = row["grade"]
    grade = default_grade if grade is None else grade
    if grade not in row.get("grades", [default_grade]) or grade not in (36, 55, 105):
        raise ValueError(f"ASTM F1554 grade {grade} is unavailable for {size}")
    default_class = row["thread_class"]
    if thread_class is None:
        designation = default_class
    else:
        designation = f"{default_class.rsplit('-', 1)[0]}-{thread_class}"
        if designation not in row.get("thread_classes", [default_class]):
            raise ValueError(f"Thread class {thread_class} is unavailable for {size}")
    pitch = MM_PER_INCH / tpi
    radius = diameter / 2
    thread_radius = positive_mm(radius - 3 * math.sqrt(3) * pitch / 16, "Thread pitch radius")
    result.update(length_mm=total, length_in=length, diameter_mm=diameter, pitch_mm=pitch,
                  pitch_diameter_mm=2 * thread_radius, thread_class=designation, grade=grade,
                  projection_thread_in=projection_thread, embedment_thread_in=embedment_thread)
    if head and (embedment_thread or hooked):
        raise ValueError("A headed anchor uses a plain embedded head and one projecting thread")
    if hooked:
        if embedment_thread:
            raise ValueError("The right-angle hook has a plain embedded leg")
        if hook_length is None or inside_bend_radius is None:
            raise ValueError("Supply both the inside hook length and inside bend radius")
        return bent_anchor_rod(result, total, top, radius, thread_radius, hook_length, inside_bend_radius)
    if fully_threaded:
        result.update(datum="Embedded end Z = 0 mm, projecting end along +Z",
                      representation="Fully threaded straight anchor rod with a smooth pitch-diameter envelope")
        return f'units("mm")\ncomponent = cyl({thread_radius}, {total}, segs=64, z0=0)\n', result
    profile = [(radius,bottom), (radius,total-top), (thread_radius,total-top), (thread_radius,total)]
    if head:
        flats = positive_number(head["across_flats_in"], "Head width across flats (in)") * MM_PER_INCH
        height = positive_number(head["height_in"], "Head height (in)") * MM_PER_INCH
        if flats <= diameter:
            raise ValueError("The hex head must be wider than the rod")
        form = "Hex" if head_form == "hex" else "Heavy hex"
        profile[0] = (radius, -height / 2)
        result.update(head_form=head_form or "heavy-hex", head_flats_mm=flats, head_height_mm=height,
                      overall_length_mm=total + height,
                      datum="Head bearing plane Z = 0 mm, projecting end along +Z",
                      representation=f"{form} headed anchor rod with a smooth pitch-diameter projection")
        if "source_url" in head:
            result["head_source_url"] = head["source_url"]
        return (f'units("mm")\ncomponent = cyl({flats / math.sqrt(3)}, {height}, segs=6, z0={-height})'
                f' | union(revolve({profile}, segs=64))\n'), result
    if bottom:
        profile[:0] = [(thread_radius,0), (thread_radius,bottom)]
    result.update(datum="Embedded end Z = 0 mm, projecting end along +Z",
                  representation="Straight anchor rod with smooth pitch-diameter end thread envelopes")
    return f'units("mm")\ncomponent = revolve({profile}, segs=64)\n', result


def bent_anchor_rod(result, length, thread_length, radius, thread_radius, hook_length, inside_bend_radius):
    hook = positive_number(hook_length, "Inside hook length (in)") * MM_PER_INCH
    inside = positive_number(inside_bend_radius, "Inside bend radius (in)") * MM_PER_INCH
    shoulder = length - thread_length
    if hook <= inside or shoulder <= inside:
        raise ValueError("The hook and plain shank must extend past the bend tangent points")
    centerline = inside + radius
    angles = [math.pi * i / 64 for i in range(33)]
    path = [(0, 0, shoulder)] + [
        (centerline * (1 - math.cos(a)), 0, inside - centerline * math.sin(a)) for a in angles
    ] + [(hook + radius, 0, -radius)]
    section = [(radius * math.cos(math.tau * i / 64), radius * math.sin(math.tau * i / 64))
               for i in range(64)]
    overlap = min((shoulder - inside) / 2, radius / 2)
    result.update(hook_length_in=hook_length, inside_bend_radius_in=inside_bend_radius, bend_angle_deg=90,
                  datum="Inside hook face Z = 0 mm, projection along +Z and hook leg along +X",
                  representation="Right-angle anchor rod with a circular bend and smooth pitch-diameter projection")
    return (
        'units("mm")\n'
        f"component = sweep({section}, {path})"
        f" | union(cyl({thread_radius}, {thread_length + overlap}, segs=64, z0={shoulder - overlap}))\n"
    ), result


def shear_stud(dimensions, size, length, standard, head_diameter=None):
    row, result = sourced_row(dimensions, standard, size)
    if "length_range_mm" in row:
        low, high = row["length_range_mm"]
        if not low <= length <= high:
            raise ValueError(f"Installed length must be {low:g} to {high:g} mm for {size}")
    else:
        check_length(row, size, length, "mm")
    shank = positive_mm(row["diameter_mm"], "Stud diameter") / 2
    default_head = positive_mm(row["head_diameter_mm"], "Head diameter")
    head_diameter = default_head if head_diameter is None else head_diameter
    if head_diameter not in row.get("head_diameters_mm", [default_head]):
        raise ValueError(f"Head diameter {head_diameter:g} mm is unavailable for {size}")
    head = head_diameter / 2
    thickness = positive_mm(row["head_height_mm"], "Head thickness")
    collar = positive_mm(row["collar_diameter_mm"], "Approximate weld collar diameter") / 2
    collar_height = positive_mm(row["collar_height_mm"], "Approximate weld collar height")
    if not shank < min(head, collar) or collar_height + thickness >= length:
        raise ValueError("The head and weld collar must leave a straight stud shank")
    shoulder = length - thickness
    profile = [(collar, 0), (shank, collar_height), (shank, shoulder), (head, shoulder), (head, length)]
    result.update(length_mm=length, diameter_mm=2 * shank, head_diameter_mm=2 * head, head_height_mm=thickness,
                  collar_diameter_mm=2 * collar, collar_height_mm=collar_height, material=row["material"],
                  datum="Steel plate contact plane Z = 0 mm, head top at the installed length",
                  representation="Installed headed shear stud with a simplified conical weld collar")
    return f'units("mm")\ncomponent = revolve({profile}, segs=64)\n', result


def u_rebar(dimensions, size, leg_a, width, leg_c, standard, inside_radius=None):
    return right_angle_rebar(dimensions, size, leg_a, width, standard, leg_c=leg_c, inside_radius=inside_radius)


def right_angle_rebar(dimensions, size, leg_a, width, standard, *, leg_c=None, inside_radius=None):
    row, result = sourced_row(dimensions, standard, size)
    diameter = positive_mm(row["diameter_mm"], "Nominal bar diameter")
    minimum_radius = positive_mm(row["inside_radius_mm"], "Minimum scheduling bend radius")
    inside = minimum_radius if inside_radius is None else positive_mm(inside_radius, "Inside bend radius")
    if inside < minimum_radius:
        raise ValueError(f"The inside bend radius must be at least {minimum_radius:g} mm")
    end_projection = positive_mm(row["end_projection_mm"], "Minimum end projection")
    radius = diameter / 2
    centerline = inside + radius
    tangent = inside + diameter
    minimum_leg = max(end_projection, tangent + max(5 * diameter, 90))
    angles = [math.pi * i / 64 for i in range(33)]
    right_bend = [(width - tangent + centerline * math.sin(a), 0, tangent - centerline * math.cos(a))
                  for a in angles]
    if standard == L_REBAR_STANDARD:
        if min(leg_a, width) < minimum_leg:
            raise ValueError(f"Both legs must be at least {minimum_leg:g} mm")
        path = [(0, 0, radius), *right_bend, (width - radius, 0, leg_a)]
        schedule_length = leg_a + width - 0.5 * inside - diameter
        centreline_length = leg_a + width - 2 * tangent + math.pi * centerline / 2
        result.update(shape_code="11", leg_a_mm=leg_a, leg_b_mm=width,
                      representation="Shape 11 L-bar with a nominal round section and one quarter-circle bend")
    else:
        minimum_width = positive_mm(row["bend_spacing_mm"], "Minimum width between bends")
        crossbar = width - 2 * tangent
        if min(leg_a, leg_c) < minimum_leg:
            raise ValueError(f"Both legs must be at least {minimum_leg:g} mm")
        if width < minimum_width or crossbar < 4 * diameter:
            raise ValueError(f"The width must be at least {max(minimum_width, 2 * tangent + 4 * diameter):g} mm")
        path = [(radius, 0, leg_a)]
        path.extend((tangent - centerline * math.cos(a), 0, tangent - centerline * math.sin(a)) for a in angles)
        path.extend(right_bend)
        path.append((width - radius, 0, leg_c))
        schedule_length = leg_a + width + leg_c - inside - 2 * diameter
        centreline_length = leg_a + leg_c - 2 * tangent + crossbar + math.pi * centerline
        result.update(shape_code="21", leg_a_mm=leg_a, width_b_mm=width, leg_c_mm=leg_c,
                      straight_between_bends_mm=crossbar,
                      representation="Shape 21 U-bar with a nominal round section and two quarter-circle bends")
    section = [(radius * math.cos(math.tau * i / 64), radius * math.sin(math.tau * i / 64))
               for i in range(64)]
    mandrel = row.get("mandrel_diameter_mm", 2 * minimum_radius)
    if 2 * inside > mandrel + diameter:
        base_shape = result["shape_code"]
        result.update(base_shape_code=base_shape, shape_code="99",
                      representation=f"Shape 99 using the Shape {base_shape} layout and a custom bend radius")
        schedule_length = centreline_length
    result.update(diameter_mm=diameter, inside_bend_radius_mm=inside, bend_angle_deg=90,
                  schedule_length_mm=schedule_length, geometric_centreline_mm=centreline_length,
                  rounded_cut_length_mm=25 * math.ceil(schedule_length / 25), grade=row["grade"],
                  datum="Outside bottom at Z = 0 mm, outside left at X = 0 mm")
    return f'units("mm")\ncomponent = sweep({section}, {path})\n', result


def pin_component(dimensions, size, length, standard, *, point_form="A",
                  hole_spacing=None, hole_axis=None, split_hole=None, fit="m6", material_code="St",
                  material_form=None, pin_type=None, chamfer_ends=2):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    taper_series = standard == TAPER_PIN_STANDARD and "pin_types" in dimensions
    slotted_series = standard in (SLOTTED_PIN_STANDARD, LIGHT_SLOTTED_PIN_STANDARD) and "materials" in dimensions
    coiled_series = standard in COILED_PIN_STANDARDS and "materials" in dimensions
    extended_20 = ((taper_series or slotted_series
                    or standard in (*TAPPED_PIN_STANDARDS, HEADLESS_CLEVIS_PIN_STANDARD,
                                    CLEVIS_PIN_STANDARD, UNHARDENED_PIN_STANDARD))
                   and length > 200 and length % 20 == 0)
    extended_external = standard == EXTERNAL_THREAD_TAPER_PIN_STANDARD and length > 400 and length % 40 == 0
    hardened_series = standard == DOWEL_PIN_STANDARD and "material_forms" in dimensions
    extended_dowel = hardened_series and length > 100 and length % 20 == 0
    coiled_limit = 120 if standard == LIGHT_COILED_PIN_STANDARD else 200
    extended_coiled = coiled_series and length > coiled_limit and length % 20 == 0
    if not (extended_20 or extended_external or extended_dowel or extended_coiled):
        check_length(row, size, length, "mm")
    radius = result["diameter_mm"] / 2
    if standard in TAPPED_PIN_STANDARDS:
        if standard == UNHARDENED_TAPPED_PIN_STANDARD:
            materials = dimensions["materials"]
            if material_code not in materials:
                raise ValueError(f"{standard} requires one of {tuple(materials)}")
            result.update(
                material_code=material_code, material=materials[material_code]["name"],
                hardness_hv30=materials[material_code]["hardness_hv30"],
                max_roughness_ra_um=dimensions["max_roughness_ra_um"],
                designation=f"ISO 8733 – {size} × {length:g} – {material_code}",
            )
        return tapped_pin(row, result, radius, length, standard)
    if standard == EXTERNAL_THREAD_TAPER_PIN_STANDARD:
        return external_thread_taper_pin(row, result, radius, length)
    if standard == TAPER_PIN_STANDARD:
        if taper_series:
            types = dimensions["pin_types"]
            pin_type = pin_type or "A"
            if pin_type not in types:
                raise ValueError(f"{standard} requires one of {tuple(types)}")
            row = {**row, "pin_type": pin_type}
            result.update(
                **types[pin_type], material=dimensions["material"],
                designation=f"ISO 2339 – {pin_type} – {size} × {length:g} – St",
            )
        elif pin_type is not None and pin_type != row["pin_type"]:
            raise ValueError(f"{size} only provides pin type {row['pin_type']}")
        return taper_pin(row, result, radius, length)
    if standard == CLEVIS_PIN_STANDARD:
        return clevis_pin(row, result, radius, length, hole_axis, split_hole)
    if standard == HEADLESS_CLEVIS_PIN_STANDARD:
        return headless_clevis_pin(row, result, radius, length, hole_spacing, split_hole)
    if slotted_series:
        materials = dimensions["materials"]
        if material_code not in materials:
            raise ValueError(f"{standard} requires one of {tuple(materials)}")
        if chamfer_ends not in (1, 2) or (chamfer_ends == 1 and result["diameter_mm"] < 10):
            raise ValueError("A single chamfer is available at nominal diameters of 10 mm and above")
        result.update(
            material_code=material_code, material=materials[material_code],
            bore_fit="H12", chamfer_ends=chamfer_ends,
            min_double_shear_kn=None if material_code == "A" else row["min_double_shear_kn"],
            designation=f"{standard.split(':', 1)[0]} – {size} × {length:g} – {material_code}",
        )
        return slotted_pin(row, result, length, light=standard == LIGHT_SLOTTED_PIN_STANDARD, chamfer_ends=chamfer_ends)
    if standard == SLOTTED_PIN_STANDARD:
        if material_code != "St" or chamfer_ends != 2:
            raise ValueError("This legacy dataset provides the original steel geometry with two chamfers")
        return slotted_pin(row, result, length)
    if standard in COILED_PIN_STANDARDS:
        if coiled_series:
            materials = dimensions["materials"]
            if material_code not in materials:
                raise ValueError(f"{standard} requires one of {tuple(materials)}")
            result.update(
                material_code=material_code, material=materials[material_code],
                bore_fit="H12", min_double_shear_kn=row["min_double_shear_kn"][material_code],
                designation=f"{standard.split(':', 1)[0]} – {size} × {length:g} – {material_code}",
            )
        elif material_code != "St":
            raise ValueError("This legacy dataset provides the original steel geometry")
        return coiled_pin(row, result, length)
    if standard == PARALLEL_GROOVED_PIN_STANDARD:
        return parallel_grooved_pin(row, result, length)
    if standard in TAPER_GROOVED_PIN_STANDARDS or standard in CENTRE_GROOVED_PIN_STANDARDS:
        return lofted_grooved_pin(row, result, length, standard)
    if standard in HEADED_GROOVED_PIN_STANDARDS:
        return headed_grooved_pin(row, result, length, standard, point_form)
    if standard == SPLIT_PIN_STANDARD:
        return split_pin(row, result, length)
    chamfer = positive_mm(row["chamfer_length_mm"], "End chamfer length")
    angle = positive_number(row["chamfer_angle_deg"], "End chamfer angle to axis (deg)")
    if 2 * chamfer >= length or angle >= 90:
        raise ValueError("Both chamfers must fit within the pin")
    end_radius = positive_mm(radius - chamfer * math.tan(math.radians(angle)), "End radius")
    profile = [(end_radius, 0), (radius, chamfer),
               (radius, length - chamfer), (end_radius, length)]
    result.update(length_mm=length, chamfer_length_mm=chamfer, chamfer_angle_deg=angle,
                  datum="First end face Z = 0 mm, opposite end along +Z")
    if standard == UNHARDENED_PIN_STANDARD:
        materials = dimensions["materials"]
        fits = dimensions["fits"]
        if fit not in fits or material_code not in materials:
            raise ValueError(f"{standard} requires one of {tuple(fits)} and one of {tuple(materials)}")
        result.update(
            fit=fit, material_code=material_code, material=materials[material_code]["name"],
            hardness_hv30=materials[material_code]["hardness_hv30"], max_roughness_ra_um=fits[fit],
            designation=f"ISO 2338 – {size} {fit} × {length:g} – {material_code}",
            representation="Unhardened parallel pin with nominal body and flat chamfered ends",
        )
    else:
        result.update(fit=row["fit"], pin_type=row.get("pin_type"),
                      representation="Hardened parallel dowel pin with nominal cylindrical body and chamfered ends")
        if hardened_series:
            forms = dimensions["material_forms"]
            material_form = material_form or "A"
            if material_form not in forms:
                raise ValueError(f"{standard} requires one of {tuple(forms)}")
            form = forms[material_form]
            result.update(
                **form, max_roughness_ra_um=dimensions["max_roughness_ra_um"],
                designation=f"ISO 8734 – {size} × {length:g} – {form['designation_suffix']}",
            )
        elif material_form is not None and material_form != row["pin_type"]:
            raise ValueError(f"{size} only provides material form {row['pin_type']}")
    return f'units("mm")\ncomponent = revolve({profile}, segs=64)\n', result


def crowned_pin_end(radius, rise, pole, direction):
    sphere_radius = (radius ** 2 + rise ** 2) / (2 * rise)
    profile = [(0, pole)]
    for step in range(1, 16):
        r = radius * step / 16
        z = pole + direction * r ** 2 / (sphere_radius + math.sqrt(sphere_radius ** 2 - r ** 2))
        profile.append((r, z))
    profile.append((radius, pole + direction * rise))
    return profile


def tapped_pin(row, result, radius, length, standard):
    a, c, thread, pitch, entry, t1, t2, t3 = (
        positive_mm(row[f"{key}_mm"], key.replace("_", " "))
        for key in ("mouth_bevel", "insertion_lead", "thread_diameter", "pitch",
                    "entry_diameter", "thread_depth", "drill_depth", "entry_depth")
    )
    unhardened = standard == UNHARDENED_TAPPED_PIN_STANDARD
    form = row.get("form")
    if not unhardened and form not in ("A", "B"):
        raise ValueError(f"{standard} requires pin form A or B")
    tapered = standard == TAPPED_TAPER_PIN_STANDARD
    large_radius = radius + (length - a - c) / 100 if tapered else radius
    bevel_slope = math.tan(math.radians(15))
    entry_slope = math.tan(math.radians(60))
    thread_radius = (thread - 3 * math.sqrt(3) * pitch / 8) / 2
    drill_radius = (thread - 5 * math.sqrt(3) * pitch / 8) / 2
    mouth_radius = large_radius - a * bevel_slope
    tip_radius = radius - c * bevel_slope
    entry_end = t3 + (entry / 2 - thread_radius) / entry_slope
    drill_tip = t2 + drill_radius / math.tan(math.radians(59))
    if not (0 < drill_radius < thread_radius < thread / 2 < entry / 2 < mouth_radius
            and 0 < tip_radius and t3 < entry_end < t1 < t2 < drill_tip < length - c
            and a < length - c):
        raise ValueError("The extraction hole and both end profiles must fit inside the pin")

    profile = [(tip_radius, 0)]
    if tapered:
        crown_radius = (radius ** 2 + c ** 2) / (2 * c)
        profile = crowned_pin_end(radius, c, 0, 1)
    elif not unhardened and form == "A":
        crown_radius = 2 * radius
        linear = 2 * (crown_radius - bevel_slope * tip_radius)
        quadratic = 1 + bevel_slope ** 2
        rise = 2 * tip_radius ** 2 / (linear + math.sqrt(linear ** 2 - 4 * quadratic * tip_radius ** 2))
        profile = crowned_pin_end(tip_radius + rise * bevel_slope, rise, 0, 1)
    else:
        crown_radius = None
    if not tapered:
        profile.append((radius, c))
    profile.extend([
        (large_radius, length - a), (mouth_radius, length),
        (entry / 2, length), (entry / 2, length - t3), (thread_radius, length - entry_end),
        (thread_radius, length - t1), (drill_radius, length - t1),
        (drill_radius, length - t2), (0, length - drill_tip),
    ])
    result.update(
        length_mm=length, form=form, fit=row["fit"], material=result["material"] if unhardened else row["material"],
        thread_class=f"M{thread:g} × {pitch:g}-6H",
        thread_depth_mm=t1, drill_depth_mm=t2, entry_depth_mm=t3, entry_diameter_mm=entry,
        thread_envelope_diameter_mm=2 * thread_radius, drill_diameter_mm=2 * drill_radius,
        crown_radius_mm=crown_radius, insertion_lead_mm=c,
        datum="Insertion end Z = 0 mm, extraction opening at the opposite end",
        representation="Hardened parallel dowel pin with a blind extraction hole and smooth thread envelope",
    )
    if tapered:
        result.update(
            taper_ratio=50, large_shank_diameter_mm=2 * large_radius, surface_finish=row["surface_finish"],
            surface_roughness_ra_um=row["surface_roughness_ra_um"],
            representation="Unhardened 1:50 taper pin with a blind extraction hole and smooth thread envelope",
        )
    if unhardened:
        result["representation"] = "Unhardened parallel pin with a blind extraction hole and smooth thread envelope"
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def external_thread_taper_pin(row, result, radius, length):
    a, b, thread, pitch, dog, z = (
        positive_mm(row[f"{key}_mm"], key.replace("_", " "))
        for key in ("transition_length", "projection", "thread_diameter", "pitch", "dog_diameter", "dog_length")
    )
    transition_end = length - b
    cone_end = transition_end - a
    large_radius = radius + cone_end / 100
    thread_radius = (thread - 3 * math.sqrt(3) * pitch / 8) / 2
    dog_radius = dog / 2
    dog_start = length - z
    runout = thread_radius - dog_radius
    edge = min(0.20, radius * 0.06)
    if not (0 < dog_radius < thread_radius < large_radius and edge < cone_end
            and transition_end < dog_start - runout and runout < 2 * pitch):
        raise ValueError("The thread and dog point must fit past the tapered body")

    profile = []
    for step in range(13):
        angle = math.pi * step / 24
        axial = edge * (1 - math.cos(angle))
        profile.append((radius - edge + edge * math.sin(angle) + axial / 100, axial))
    dog_rise = dog - math.sqrt(dog ** 2 - dog_radius ** 2)
    if dog_rise >= z:
        raise ValueError("The dog point crown must fit inside the specified dog length")
    profile.extend([
        (large_radius, cone_end), (thread_radius, transition_end),
        (thread_radius, dog_start - runout), (dog_radius, dog_start),
    ])
    profile.extend(reversed(crowned_pin_end(dog_radius, dog_rise, length, -1)))
    result.update(
        length_mm=length, fit=row["fit"], material=row["material"], thread_class=f"M{thread:g} × {pitch:g}-6g",
        taper_ratio=50, large_shank_diameter_mm=2 * large_radius, tapered_body_length_mm=cone_end,
        transition_length_mm=a, projection_mm=b, thread_envelope_diameter_mm=2 * thread_radius,
        dog_diameter_mm=dog, dog_length_mm=z, dog_crown_radius_mm=dog,
        datum="Small body end Z = 0 mm, dog tip at the overall length",
        representation="Unhardened 1:50 taper pin with smooth external thread envelope and crowned dog point",
    )
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def taper_pin(row, result, radius, length):
    rise = positive_mm(row["end_allowance_mm"], "End allowance")
    if 2 * rise >= length or rise >= radius:
        raise ValueError("The end crowns must fit within the pin")
    large_radius = radius + (length - 2 * rise) / 100
    profile = crowned_pin_end(radius, rise, 0, 1)
    profile.extend(reversed(crowned_pin_end(large_radius, rise, length, -1)))
    result.update(length_mm=length, pin_type=row["pin_type"], fit=row["fit"],
                  end_allowance_mm=rise, taper_ratio=50, large_shank_diameter_mm=2 * large_radius,
                  datum="Small-end crown tip Z = 0 mm, nominal diameter at the cone shoulder",
                  representation="Unhardened taper pin with 1:50 diameter taper and spherical crown envelopes")
    return f'units("mm")\ncomponent = revolve({profile}, segs=64)\n', result


def clevis_pin(row, result, radius, length, hole_axis=None, split_hole=None):
    head = positive_mm(row["head_diameter_mm"], "Head diameter")
    height = positive_mm(row["head_height_mm"], "Head height")
    chamfer = positive_mm(row["chamfer_length_mm"], "End chamfer length")
    tip_radius = positive_mm(radius - chamfer * math.tan(math.pi / 6), "Tip radius")
    if head <= 2 * radius or chamfer >= length:
        raise ValueError("The clevis pin must have a wider head and room for the tip chamfer")
    pin_type = row["pin_type"]
    if pin_type not in ("A", "B"):
        raise ValueError("Expected clevis pin type A or B")
    if pin_type == "A" and (hole_axis is not None or split_hole is not None):
        raise ValueError("Split-pin hole options require a type B pin")
    profile = [(head / 2, -height), (head / 2, 0), (radius, 0)]
    head_detail = row.get("head_edge_mm") is not None
    if head_detail:
        edge = positive_mm(row["head_edge_mm"], "Head edge chamfer")
        fillet = positive_mm(row["under_head_radius_mm"], "Under-head radius")
        if edge >= min(height, head / 2) or fillet >= min(head / 2 - radius, length - chamfer):
            raise ValueError("The head chamfer and under-head radius must fit the headed pin")
        profile = [(head / 2 - edge, -height), (head / 2, -height + edge), (head / 2, 0)]
        for step in range(13):
            angle = -math.pi / 2 - math.pi * step / 24
            profile.append((radius + fillet * (1 + math.cos(angle)), fillet * (1 + math.sin(angle))))
        result.update(
            head_edge_mm=edge, under_head_radius_mm=fillet, fit=row["fit"], material=row["material"],
        )
    profile.extend([(radius, length - chamfer), (tip_radius, length)])
    shape = f"component = revolve({profile}, segs=64)"
    if pin_type == "B":
        hole = positive_mm(row["split_hole_mm"] if split_hole is None else split_hole, "Split-pin hole diameter")
        minimum = positive_mm(row["hole_end_distance_mm"], "Hole axis to shank end")
        center = length - minimum if hole_axis is None else positive_mm(hole_axis, "Hole axis from head")
        offset = minimum if hole_axis is None else length - center
        if hole >= 2 * radius or center - hole / 2 <= 0 or offset <= hole / 2 or offset < minimum - 1e-9:
            raise ValueError("The split-pin hole must fit through the shank")
        cutter_rotation = " | rot(0,0,2.8125)" if head_detail else ""
        shape += (f" | cut(cyl({hole / 2}, {4 * radius}, segs=64, z0={-2 * radius})"
                  f"{cutter_rotation} | rot(0,90,0) | move(0,0,{center}))")
        result.update(split_hole_mm=hole, hole_end_distance_mm=offset, hole_axis_from_head_mm=center)
    result.update(length_mm=length, pin_type=pin_type, head_diameter_mm=head, head_height_mm=height,
                  chamfer_length_mm=chamfer, chamfer_angle_deg=30,
                  datum="Under-head bearing plane Z = 0 mm, shank along +Z",
                  representation=f"Headed clevis pin type {pin_type} with nominal shank and head envelope")
    return f'units("mm")\n{shape}\n', result


def headless_clevis_pin(row, result, radius, length, hole_spacing, split_hole):
    chamfer = positive_mm(row["chamfer_length_mm"], "End chamfer length")
    tip_radius = positive_mm(radius - chamfer * math.tan(math.pi / 6), "Tip radius")
    pin_type = row["pin_type"]
    if 2 * chamfer >= length or pin_type not in ("A", "B"):
        raise ValueError("Expected type A or B with room for both end chamfers")
    profile = [(tip_radius, 0), (radius, chamfer), (radius, length - chamfer), (tip_radius, length)]
    shape = f"component = revolve({profile}, segs=64)"
    if pin_type == "A" and (hole_spacing is not None or split_hole is not None):
        raise ValueError("Split-pin hole options require a type B pin")
    if pin_type == "B":
        hole_mm = row["split_hole_mm"] if split_hole is None else split_hole
        hole = positive_mm(hole_mm, "Split-pin hole diameter")
        minimum = positive_mm(row["hole_end_distance_min_mm"], "Minimum hole end distance")
        spacing = length - 2 * minimum if hole_spacing is None else positive_mm(hole_spacing, "Hole spacing")
        offset = (length - spacing) / 2
        if not (hole < 2 * radius and hole < spacing and offset >= minimum - 1e-9
                and hole / 2 < offset):
            raise ValueError("The holes must fit the shank and preserve the minimum end distance")
        for center in (offset, length - offset):
            shape += (f" | cut(cyl({hole / 2}, {4 * radius}, segs=64, z0={-2 * radius})"
                      f" | rot(0,0,2.8125) | rot(0,90,0) | move(0,0,{center}))")
        result.update(
            split_hole_mm=hole, hole_end_distance_mm=offset, hole_spacing_mm=spacing,
            hole_axes_mm=[offset, length - offset],
        )
    result.update(
        length_mm=length, pin_type=pin_type, fit=row["fit"], material=row["material"],
        chamfer_length_mm=chamfer, chamfer_angle_deg=30,
        datum="First end face Z = 0 mm, opposite end along +Z",
        representation=f"Headless clevis pin type {pin_type} with nominal shank and chamfered ends",
    )
    return f'units("mm")\n{shape}\n', result


def slotted_pin(row, result, length, *, light=False, chamfer_ends=2):
    free_od = positive_mm(row["free_od_mm"], "Free outside diameter")
    wall = positive_mm(row["wall_mm"], "Wall thickness")
    end_od = positive_mm(row["end_od_mm"], "Lead-in diameter")
    chamfer = positive_mm(row["chamfer_length_mm"], "Lead-in length")
    slot = positive_mm(row["slot_width_mm"], "Free slot width")
    inner = free_od - 2 * wall
    if not slot < inner < end_od < result["diameter_mm"] < free_od or chamfer_ends * chamfer >= length:
        raise ValueError("The slot, lead-ins and wall must fit within the free pin envelope")
    profile = [(end_od / 2, 0), (free_od / 2, chamfer)]
    if chamfer_ends == 2:
        profile.extend([(free_od / 2, length - chamfer), (end_od / 2, length)])
    else:
        profile.append((free_od / 2, length))
    script = (
        'units("mm")\n'
        f"component = revolve({profile}, segs=64)"
        f" | cut(cyl({inner / 2}, {length + 2}, segs=64, z0=-1))"
        f" | cut(box({free_od}, {slot}, {length + 2}, z0=-1) | move({free_od / 2},0,0))\n"
    )
    result.update(length_mm=length, free_od_mm=free_od, end_od_mm=end_od, wall_mm=wall,
                  slot_width_mm=slot, chamfer_length_mm=chamfer,
                  datum="First end face Z = 0 mm, slot opening along +X",
                  representation="Free-state heavy slotted spring pin with longitudinal opening and two lead-ins")
    if light:
        result["representation"] = "Free-state light-duty slotted spring pin with a longitudinal opening"
    elif chamfer_ends == 1:
        result["representation"] = "Free-state heavy slotted spring pin with longitudinal opening and one lead-in"
    return script, result


def coiled_pin(row, result, length):
    free_od = positive_mm(row["free_od_mm"], "Free outside diameter")
    wall = positive_mm(row["wall_mm"], "Strip radial thickness")
    end_od = positive_mm(row["end_od_mm"], "Lead-in diameter")
    chamfer = positive_mm(row["chamfer_length_mm"], "Lead-in length")
    turns = positive_number(row["turns"], "Coil turns")
    gap = positive_mm(row["coil_gap_mm"], "Gap between coil layers")
    radius = free_od / 2
    step_radial = wall + gap
    if not end_od < result["diameter_mm"] < free_od or 2 * chamfer >= length:
        raise ValueError("The lead-ins must fit within the free pin envelope")
    if not 1 < turns <= 4 or radius - turns * step_radial - wall <= 0:
        raise ValueError("Coil turns and strip thickness must leave an open inner profile")
    steps = math.ceil(turns * 96)
    outside, inside = [], []
    for step in range(steps + 1):
        turn = turns * step / steps
        theta = 2 * math.pi * turn
        r = radius - turn * step_radial
        x, y = math.cos(theta), math.sin(theta)
        outside.append((r * x, r * y))
        inside.append(((r - wall) * x, (r - wall) * y))
    strip = outside + list(reversed(inside))
    # Leave numerical clearance at the two cylindrical stations. The tube
    # is otherwise trimmed by both lead-ins.
    trim_radius = radius + 0.0001
    limit = [(end_od / 2, -0.01), (end_od / 2, 0), (trim_radius, chamfer),
             (trim_radius, length - chamfer), (end_od / 2, length), (end_od / 2, length + 0.01)]
    script = (
        'units("mm")\n'
        f"component = extrude2d({strip}, 0, {length})"
        f" | intersect(revolve({limit}, segs=96))\n"
    )
    result.update(length_mm=length, free_od_mm=free_od, end_od_mm=end_od, wall_mm=wall,
                  turns=turns, coil_gap_mm=gap, chamfer_length_mm=chamfer,
                  datum="First end face Z = 0 mm, coil axis along +Z",
                  representation="Free-state coiled strip with simplified spiral and trimmed lead-ins")
    return script, result


def parallel_grooved_pin(row, result, length):
    diameter = result["diameter_mm"]
    radius = diameter / 2
    expanded = positive_mm(row["expanded_diameter_mm"], "Expanded steel diameter") / 2
    nose = positive_mm(row["nose_length_mm"], "Insertion nose length")
    pilot = positive_mm(row["pilot_length_mm"], "Insertion pilot length")
    tail = positive_mm(row["tail_length_mm"], "Rear crown length")
    root = positive_mm(radius - positive_mm(row["cad_groove_depth_mm"], "Selected groove depth"), "Groove root radius")
    if not radius < expanded or not nose < pilot < length - tail or nose >= diameter:
        raise ValueError("The expansion, pilot and rear crown must fit within the grooved pin")

    flank = math.radians(35)
    flank_length = math.sqrt(expanded ** 2 - (root * math.sin(flank)) ** 2) - root * math.cos(flank)
    lip_x, lip_y = root + flank_length * math.cos(flank), flank_length * math.sin(flank)
    lip_angle = math.atan2(lip_y, lip_x)
    shoulder = 2 * lip_angle
    sector = math.tau / 3
    if 2 * shoulder >= sector:
        raise ValueError("The three groove shoulders must leave cylindrical lands")
    outline = []
    for index in range(3):
        direction = index * sector
        outline.extend((r * math.cos(direction + angle), r * math.sin(direction + angle))
                       for r, angle in ((expanded, -lip_angle), (root, 0), (expanded, lip_angle)))
        for step in range(13):
            angle = direction + shoulder + (sector - 2 * shoulder) * step / 12
            outline.append((radius * math.cos(angle), radius * math.sin(angle)))

    nose_radius = math.sqrt(nose * (2 * diameter - nose))
    angle = math.degrees(math.atan2(expanded - nose_radius, pilot - nose))
    if not 15 <= angle <= 30:
        raise ValueError("The insertion lead-in must form a 15 to 30 degree angle to the pin axis")
    # Keep the facets of the trimming solid clear of the expanded groove lips.
    trim_segments = 24
    trim = expanded / math.cos(math.pi / trim_segments) + 0.002
    rear_curve = (trim ** 2 + tail ** 2) / (2 * tail)
    profile = [(math.sqrt(z * (2 * diameter - z)), z) for z in (nose * i / 4 for i in range(5))]
    profile.append((trim, pilot))
    profile.extend((math.sqrt(z * (2 * rear_curve - z)), length - z)
                   for z in (tail * i / 4 for i in range(4, -1, -1)))
    result.update(length_mm=length, expanded_diameter_mm=2 * expanded, nose_length_mm=nose,
                  pilot_length_mm=pilot, tail_length_mm=tail, lead_in_angle_deg=angle,
                  groove_count=3, groove_angle_deg=70, cad_groove_depth_mm=radius - root,
                  material="Steel", datum="Insertion crown tip Z = 0 mm, opposite crown tip Z = length",
                  representation="Full-length parallel grooved steel pin with raised lips, a tapered pilot and rounded ends")
    return (
        'units("mm")\n'
        f"component = extrude2d({outline}, -1, {length + 1})"
        f" | intersect(revolve({profile}, segs={trim_segments}) | rot(0,0,0.9))\n"
    ), result


def taper_grooved_section(radius, expanded, samples_per_sector):
    """Align the groove lips with a perimeter sample of the Sculta loft."""
    sector_angle = math.tau / 3
    half_flank = math.radians(35)
    flank_samples = 3
    lower, upper = radius / 2, radius
    for _ in range(48):
        root = (lower + upper) / 2
        flank = math.sqrt(expanded ** 2 - (root * math.sin(half_flank)) ** 2) - root * math.cos(half_flank)
        lip_angle = math.atan2(flank * math.sin(half_flank), root + flank * math.cos(half_flank))
        shoulder = 2 * lip_angle
        land = [(radius, shoulder + (sector_angle - 2 * shoulder) * index / 16) for index in range(17)]
        polar = [(root, 0), (expanded, lip_angle), *land, (expanded, sector_angle - lip_angle)]
        section = [(r * math.cos(angle), r * math.sin(angle)) for r, angle in polar]
        next_root = (root * math.cos(sector_angle), root * math.sin(sector_angle))
        perimeter = sum(math.dist(a, b) for a, b in zip(section, section[1:] + [next_root]))
        sampled_flank = flank_samples * perimeter / samples_per_sector
        if flank > sampled_flank:
            lower = root
        else:
            upper = root
    if abs(flank - sampled_flank) > 1e-8 * radius:
        raise ValueError("The expansion is too large for the selected groove flank geometry")
    return [(r * math.cos(angle + i * sector_angle), r * math.sin(angle + i * sector_angle))
            for i in range(3) for r, angle in polar], radius - root


def lofted_grooved_pin(row, result, length, standard):
    diameter = result["diameter_mm"]
    radius = diameter / 2
    expanded = positive_mm(row["expanded_diameter_by_length_mm"][f"{length:g}"], "Expanded steel diameter") / 2
    end = positive_mm(row["end_allowance_mm"], "End crown length")
    if not radius < expanded < 1.15 * radius or not end < min(length / 2, radius):
        raise ValueError("The expanded grooves and both crowns must fit within the pin")
    segments = 120
    grooved, groove_depth = taper_grooved_section(radius, expanded, segments // 3)
    front = [(radius * math.cos(math.tau * i / segments), radius * math.sin(math.tau * i / segments))
             for i in range(segments)]
    reverse = standard == REVERSE_TAPER_GROOVED_PIN_STANDARD
    centre = standard in CENTRE_GROOVED_PIN_STANDARDS
    half_length = standard in (HALF_TAPER_GROOVED_PIN_STANDARD, REVERSE_TAPER_GROOVED_PIN_STANDARD)
    if half_length and end >= length / 4:
        raise ValueError("Both crowns must leave room for the half-length groove")
    back_outline, back_radius = (front, radius) if reverse or centre else (grooved, expanded)
    stations = []
    for outline, limit, tip, direction in ((front, radius, 0, 1), (back_outline, back_radius, length, -1)):
        # A shallow spherical crown with a small flat at the axial datum.
        sphere = (limit ** 2 + end ** 2) / (2 * end)
        for index in range(9):
            axial = end * index / 8
            scale = max(0.005, math.sqrt(axial * (2 * sphere - axial)) / limit)
            stations.append((tip + direction * axial, [(x * scale, y * scale) for x, y in outline]))
    result.update(length_mm=length, expanded_diameter_mm=2 * expanded, end_allowance_mm=end,
                  groove_count=3, groove_angle_deg=70, cad_max_groove_depth_mm=groove_depth,
                  material="Steel", datum="Insertion crown tip Z = 0 mm, opposite crown tip Z = length",
                  representation="Full-length taper-grooved steel pin with progressive grooves and rounded ends")
    if half_length:
        stations.append((length / 2, front))
        result.update(groove_start_z_mm=length / 2,
                      representation="Half-length taper-grooved steel pin with a plain insertion half and rounded ends")
    if reverse:
        peak_z = length / 2 + end
        stations.append((peak_z, grooved))
        result.update(groove_peak_z_mm=peak_z, groove_end_z_mm=length - end,
                      representation="Reverse-taper grooved steel pin with a plain insertion half and closed grooves")
    if centre:
        middle_half = standard == HALF_CENTRE_GROOVED_PIN_STANDARD
        groove_length = length / (2 if middle_half else 3)
        start_ratio = 0.5 if middle_half else 1
        start_z = start_ratio * groove_length
        stop_z = start_z + groove_length
        if end >= start_z:
            raise ValueError("Both crowns must clear the centre grooves")
        stations.extend(((start_z, front), (stop_z, front)))
        for index in range(1, 8):
            fraction = index / 8
            expansion = math.sin(math.pi * fraction) ** 2
            profile = []
            for x, y in grooved:
                r = math.hypot(x, y)
                scale = (radius + expansion * (r - radius)) / r
                profile.append((x * scale, y * scale))
            stations.append(((start_ratio + fraction) * groove_length, profile))
        span = "half" if middle_half else "third"
        result.update(groove_start_z_mm=start_z, groove_length_mm=groove_length,
                      groove_peak_z_mm=length / 2, groove_end_z_mm=stop_z,
                      representation=f"Centre-grooved steel pin with three closed grooves over the middle {span}")
    return f'units("mm")\ncomponent = loft({stations}, segs={segments}, align=false)\n', result


def headed_grooved_pin(row, result, length, standard, point_form):
    radius = result["diameter_mm"] / 2
    expanded = positive_mm(row["expanded_diameter_mm"], "Expanded steel diameter") / 2
    head = positive_mm(row["head_diameter_mm"], "Head diameter") / 2
    point = positive_mm(row["point_length_mm"], "Point length")
    if not radius < expanded < min(1.15 * radius, head):
        raise ValueError("The expanded grooves must fit between the shank and head diameters")
    if point_form not in ("A", "B"):
        raise ValueError("Expected headed grooved pin point form A or B")
    countersunk = standard == COUNTERSUNK_HEAD_GROOVED_PIN_STANDARD
    if countersunk:
        angle = positive_number(row["countersink_angle_deg"], "Included countersink angle")
        if not 75 <= angle <= 80:
            raise ValueError("The ISO 8747 countersink angle must be between 75 and 80 degrees")
        height = (head - radius) / math.tan(math.radians(angle / 2))
        head_profile = [(head, 0), (radius, height)]
        shank_offset = f" | move(0,0,{height})"
        head_shape = "Countersunk-head"
        datum = "Flat head face Z = 0 mm, point at the overall length"
        result.update(countersink_angle_deg=angle)
    else:
        height = positive_mm(row["head_height_mm"], "Round head height")
        if height >= head:
            raise ValueError("The round head height must be less than its radius")
        sphere = (head ** 2 + height ** 2) / (2 * height)
        head_profile = [(math.sqrt(z * (2 * sphere - z)), z - height) for z in (height * i / 16 for i in range(17))]
        shank_offset = ""
        head_shape = "Round-head"
        datum = "Under-head bearing plane Z = 0 mm, point at Z = length"
        result.update(head_radius_mm=sphere)
    shank_length = length - height if countersunk else length
    if shank_length <= 2.5 * point:
        raise ValueError("The full grooves and point must fit within the selected shank length")

    segments = 120
    grooved, groove_depth = taper_grooved_section(radius, expanded, segments // 3)
    plain = [(radius * math.cos(math.tau * i / segments), radius * math.sin(math.tau * i / segments))
             for i in range(segments)]
    stations = [(-min(height, point) / 4, plain), (point / 2, plain), (point, grooved)]
    if point_form == "A":
        slope = math.tan(math.radians(20))
        tip = positive_mm(radius - point * slope, "Chamfer point radius")
        transition = (radius + tip) / 2 / radius
        stations.extend(((shank_length - point, grooved),
                         (shank_length - point / 2, [(x * transition, y * transition) for x, y in plain])))
        point_shape = "chamfer point"
    else:
        tip = positive_mm(radius - point / 4, "Pilot radius")
        pilot = [(x * tip / radius, y * tip / radius) for x, y in plain]
        stations.extend(((shank_length - 1.5 * point, grooved), (shank_length - 1.25 * point, plain),
                         (shank_length - point, pilot)))
        point_shape = "pilot point"
    stations.append((shank_length, [(x * tip / radius, y * tip / radius) for x, y in plain]))
    result.update(length_mm=length, expanded_diameter_mm=2 * expanded, head_diameter_mm=2 * head,
                  head_height_mm=height, point_length_mm=point,
                  point_form=point_form, point_diameter_mm=2 * tip, groove_count=3, groove_angle_deg=70,
                  cad_max_groove_depth_mm=groove_depth, material="Steel",
                  datum=datum, representation=f"{head_shape} grooved steel pin with a {point_shape}")
    return (
        'units("mm")\n'
        f"component = revolve({head_profile}, segs=120)"
        f" | union(loft({stations}, segs={segments}, align=false){shank_offset})\n"
    ), result


def split_pin(row, result, length):
    if "wire_diameter_mm" in row:
        return formed_split_pin(row, result, length)
    span = positive_mm(row["leg_span_mm"], "Leg span")
    clearance = positive_mm(row["leg_gap_mm"], "Gap between unformed legs")
    depth = positive_mm(row["strip_depth_mm"], "Simplified section depth")
    head = positive_mm(row["head_width_mm"], "Eye width")
    setback = positive_mm(row["head_length_mm"], "Eye end to length datum")
    extension = positive_mm(row["leg_extension_mm"], "Long-leg extension")
    envelope = math.hypot(span, depth)
    if not clearance < span < head or envelope >= result["diameter_mm"] or setback <= head / 2:
        raise ValueError("The two legs must fit within the selected split-pin hole")
    radius = head / 2
    inner = radius - (span - clearance) / 2
    center_z = -setback + radius
    outer_arc = [(radius * math.cos(-math.pi * i / 32),
                  center_z + radius * math.sin(-math.pi * i / 32)) for i in range(33)]
    inner_arc = [(inner * math.cos(math.pi + math.pi * i / 32),
                  center_z + inner * math.sin(math.pi + math.pi * i / 32)) for i in range(33)]
    outline = (
        [(span / 2, length + extension), (span / 2, 0)]
        + outer_arc
        + [(-span / 2, 0), (-span / 2, length), (-clearance / 2, length), (-clearance / 2, 0)]
        + inner_arc
        + [(clearance / 2, 0), (clearance / 2, length + extension)]
    )
    script = (
        'units("mm")\n'
        f"component = extrude2d({outline}, {-depth / 2}, {depth / 2}) | rot(90,0,0)\n"
    )
    result.update(length_mm=length, leg_extension_mm=extension, leg_span_mm=span, leg_gap_mm=clearance,
                  strip_depth_mm=depth, head_width_mm=head, head_length_mm=setback,
                  leg_envelope_diameter_mm=envelope,
                  datum="Eye-to-leg transition Z = 0 mm, unformed legs along +Z",
                  representation="Unformed split pin with eye, unequal legs and simplified constant-depth section")
    return script, result


def formed_split_pin(row, result, length):
    diameter = positive_mm(row["wire_diameter_mm"], "Paired leg diameter")
    clearance = positive_mm(row["leg_gap_mm"], "Gap between unformed legs")
    eye = positive_mm(row["head_width_mm"], "Eye width")
    setback = positive_mm(row["head_length_mm"], "Eye end to length datum")
    extension = positive_mm(row["leg_extension_mm"], "Long-leg extension")
    half_gap = clearance / 2
    wire_radius = (diameter - clearance) / 2
    eye_radius = eye / 2 - wire_radius
    eye_axis = eye / 2 - setback
    if not clearance < diameter < min(eye, result["diameter_mm"]) or eye_axis >= 0:
        raise ValueError("The half-round legs and eye must fit the split-pin dimensions")

    shoulder = []
    for step in range(17):
        t = step / 16
        x = half_gap + (eye_radius - half_gap) * t * t * (3 - 2 * t)
        shoulder.append((x, 0, eye_axis * t))
    path = [(half_gap, 0, length + extension), *shoulder]
    for step in range(1, 96):
        angle = -math.pi * step / 96
        path.append((eye_radius * math.cos(angle), 0, eye_axis + eye_radius * math.sin(angle)))
    path.extend([(-x, y, z) for x, y, z in reversed(shoulder)])
    path.append((-half_gap, 0, length))
    section = [
        (wire_radius * math.cos(math.pi * step / 24), -wire_radius * math.sin(math.pi * step / 24))
        for step in range(25)
    ]
    result.update(
        length_mm=length, leg_extension_mm=extension, leg_gap_mm=clearance,
        leg_envelope_diameter_mm=diameter, head_width_mm=eye, head_length_mm=setback,
        material=row["material"], datum="Eye-to-leg transition Z = 0 mm, unformed legs along +Z",
        representation="Unformed split pin with continuous half-round wire, an eye and unequal legs",
    )
    return f'units("mm")\ncomponent = sweep({section}, {path})\n', result


def keyway_depths(row):
    return {
        "shaft_keyway_depth_mm": positive_mm(row["shaft_keyway_depth_mm"], "Shaft keyway depth"),
        "hub_keyway_depth_mm": positive_mm(row["hub_keyway_depth_mm"], "Hub keyway depth"),
    }


def parallel_key(dimensions, size, length, standard):
    if dimensions["standard"] != standard or size not in dimensions["sizes"]:
        raise ValueError(f"{standard} size {size} is unavailable")
    row = dimensions["sizes"][size]
    check_length(row, size, length, "mm")
    width = positive_mm(row["width_mm"], "Key width")
    height = positive_mm(row["height_mm"], "Key height")
    if length <= width or row["form"] not in ("A", "B", "AB"):
        raise ValueError("Expected form A, B or AB and length greater than key width")
    radius = width / 2
    half_length = length / 2
    profile = [(-radius, -half_length), (radius, -half_length)]
    if row["form"] == "A":
        profile = [(radius * math.cos(math.pi + i * math.pi / 32),
                    -half_length + radius + radius * math.sin(math.pi + i * math.pi / 32))
                   for i in range(33)]
    if row["form"] in ("A", "AB"):
        profile.extend((radius * math.cos(i * math.pi / 32),
                        half_length - radius + radius * math.sin(i * math.pi / 32))
                       for i in range(33))
    else:
        profile.extend([(radius, half_length), (-radius, half_length)])
    return f'units("mm")\ncomponent = extrude2d({profile}, 0, {height})\n', {
        "standard": standard, "size": size, "form": row["form"], "source": row["source"],
        "width_mm": width, "height_mm": height, "length_mm": length, **keyway_depths(row),
        "datum": "Key centered about X and Y, bottom Z = 0 mm, length along Y",
        "representation": f"Deep-pattern parallel key form {row['form']} with nominal plan and height",
    }


def woodruff_key(dimensions, size, standard):
    if dimensions["standard"] != standard or size not in dimensions["sizes"]:
        raise ValueError(f"{standard} size {size} is unavailable")
    row = dimensions["sizes"][size]
    width = positive_mm(row["width_mm"], "Key width")
    height = positive_mm(row["height_mm"], "Key height")
    diameter = positive_mm(row["disk_diameter_mm"], "Disk diameter")
    radius = diameter / 2
    if height > radius:
        raise ValueError("This Woodruff key profile requires height no greater than the disk radius")
    half_angle = math.acos(1 - height / radius)
    profile = []
    for step in range(65):
        angle = half_angle * (step / 32 - 1)
        profile.append((radius * math.sin(angle), radius * (1 - math.cos(angle))))
    return (
        f'units("mm")\ncomponent = extrude2d({profile}, {-width / 2}, {width / 2}) | rot(90,0,0)\n',
        {
            "standard": standard, "size": size, "source": row["source"], "width_mm": width,
            "height_mm": height, "disk_diameter_mm": diameter,
            "chord_mm": 2 * radius * math.sin(half_angle), **keyway_depths(row),
            "datum": "Circular segment bottom Z = 0 mm, width centered along Y",
            "representation": "Woodruff key with nominal circular segment and straight thickness",
        },
    )


def bored_component(dimensions, size, standard, *, washer_form=None):
    if washer_form is not None and standard != HARDENED_WASHER_STANDARD:
        raise ValueError("--washer-form requires an ASTM F436/F436M washer recipe")
    if standard in HELICAL_INSERT_DRAWINGS:
        return helical_insert(dimensions, size, standard)
    if standard in KEY_LOCKED_INSERT_DRAWINGS:
        return key_locked_insert(dimensions, size, standard)
    if standard in (CORNER_NUTPLATE_DRAWING, REDUCED_NUTPLATE_DRAWING):
        return fixed_nutplate(dimensions, size, standard)
    if standard == NUTPLATE_DRAWING:
        return nutplate(dimensions, size, standard)
    if standard == AIRCRAFT_LOCKNUT_DRAWING:
        return aircraft_locknut(dimensions, size, standard)
    if standard == PRECISION_DOWEL_DRAWING:
        return precision_dowel(dimensions, size, standard)
    if standard in BEARING_STANDARDS:
        return bearing_envelope(dimensions, size, standard)
    if standard == PILLOW_BLOCK_SERIES:
        return pillow_block(dimensions, size)
    if standard in (SQUARE_FLANGED_BEARING_SERIES, OVAL_FLANGED_BEARING_SERIES):
        return flanged_bearing(dimensions, size, standard)
    if standard == ROUND_FLANGED_BEARING_SERIES:
        return round_flanged_bearing(dimensions, size)
    if standard == WRAPPED_BUSH_STANDARD:
        return wrapped_bush(dimensions, size, standard)
    if standard == COUNTERSUNK_WASHER_DRAWING:
        return countersunk_washer(dimensions, size, standard)
    if standard == SPRING_WASHER_DRAWING:
        return spring_washer(dimensions, size, standard)
    if standard == CONICAL_WASHER_STANDARD:
        return conical_washer(dimensions, size, standard)
    if standard in TOOTH_WASHER_STANDARDS:
        return tooth_washer(dimensions, size, standard)
    if standard == TRACK_ROLLER_SERIES:
        return track_roller(dimensions, size, standard)
    if standard in (LINEAR_BUSH_SERIES, OPEN_LINEAR_BUSH_SERIES, EWELLIX_OPEN_LINEAR_BUSH_SERIES):
        return linear_bush(dimensions, size, standard)
    if standard == FLANGED_LINEAR_BUSH_SERIES:
        return flanged_linear_bush(dimensions, size, standard)
    if standard == GUIDE_BLOCK_SERIES:
        return guide_block(dimensions, size, standard)
    if standard == BEARING_BALL_STANDARD:
        return bearing_ball(dimensions, size, standard)
    if standard == WOODRUFF_KEY_STANDARD:
        return woodruff_key(dimensions, size, standard)
    if standard in (EXTERNAL_RING_STANDARD, INTERNAL_RING_STANDARD):
        return retaining_ring(dimensions, size, standard)
    row, result = dimension_row(dimensions, standard, size, metric_thread=standard != CLEVIS_WASHER_STANDARD)
    height = positive_mm(row["thickness_mm"], "Thickness")
    if washer_form == "extra-thick":
        if "extra_thick_mm" not in row:
            raise ValueError(f"{size} has no extra-thick washer in this recipe")
        height = positive_mm(row["extra_thick_mm"], "Extra-thick washer thickness")
    if standard == TAB_WASHER_STANDARD:
        return tab_washer(row, result, height)
    if standard in (NUT_STANDARD, FLANGE_NUT_STANDARD, CASTLE_NUT_STANDARD, LOCK_NUT_STANDARD,
                    INCH_NUT_STANDARD):
        width = positive_mm(row["across_flats_mm"], "Width across flats")
        pitch = positive_mm(row["pitch_mm"], "Thread pitch")
        bore = positive_mm(result["diameter_mm"] - 5 * math.sqrt(3) * pitch / 8,
                           "Basic minor diameter")
        radius, segments = width / math.sqrt(3), 6
        result.update(across_flats_mm=width, pitch_mm=pitch,
                      representation="Straight hex body and smooth basic minor-diameter bore")
    else:
        outside = row["outside_diameter_mm"]
        if washer_form == "clipped":
            outside = row.get("clipped_outside_diameter_mm", outside)
        width = positive_mm(outside, "Outside diameter")
        bore = positive_mm(row["bore_mm"], "Clearance bore")
        radius, segments = width / 2, 64
        series = {
            WASHER_STANDARD: "Normal series",
            LARGE_WASHER_STANDARD: "Large series",
            CLEVIS_WASHER_STANDARD: "Clevis pin",
            INCH_WASHER_STANDARD: "Type A",
            HARDENED_WASHER_STANDARD: "Hardened circular",
            AIRCRAFT_WASHER_STANDARD: "Aircraft flat",
        }[standard]
        result.update(outside_diameter_mm=width, series=series,
                      representation=f"{series} plain washer envelope")
        if standard == AIRCRAFT_WASHER_STANDARD:
            result.update(material=row["material"], surface_finish=row["surface_finish"])
        if standard == CLEVIS_WASHER_STANDARD:
            if row["grade"] != "A":
                raise ValueError("ISO 8738 requires product grade A")
            result.update(material=row["material"], property_class=row["property_class"])
    if bore >= width:
        raise ValueError("The bore must be smaller than the body width")
    if standard == LOCK_NUT_STANDARD:
        return insert_lock_nut(row, result, height, radius, width, bore)
    body = f"cyl({radius:.16g}, {height}, segs={segments}, z0=0)"
    if washer_form == "clipped":
        edge = positive_mm(row.get("clip_distance_mm"), "Clipped edge distance")
        if not bore / 2 < edge < radius:
            raise ValueError("The clip must leave material between the bore and the flat outside edge")
        body += (f" | cut(box({2 * radius}, {2 * width}, {height + 2}, z0=-1)"
                 f" | move({edge + radius},0,0))")
        result.update(clipped_edge_distance_mm=edge, representation="Hardened clipped circular washer envelope")
    if washer_form is not None:
        result["washer_form"] = washer_form
    if standard == FLANGE_NUT_STANDARD:
        flange_radius = positive_mm(row["flange_diameter_mm"], "Flange diameter") / 2
        flange_thickness = positive_mm(row["flange_edge_thickness_mm"], "Flange edge thickness")
        angle = positive_number(row["flange_angle_deg"], "Flange slope (deg)")
        if flange_radius <= radius or not 15 <= angle <= 30:
            raise ValueError("Expected a wider flange and a slope from 15 to 30 degrees")
        transition = flange_thickness + (flange_radius - radius) * math.tan(math.radians(angle))
        if transition >= height:
            raise ValueError("Flange transition must fit under the wrenching body")
        profile = [(flange_radius, 0), (flange_radius, flange_thickness), (radius, transition)]
        body = (f"revolve({profile}, segs=64)"
                f" | union(cyl({radius:.16g}, {height - flange_thickness:.16g}, "
                f"segs=6, z0={flange_thickness}))")
        result.update(flange_diameter_mm=2 * flange_radius, flange_angle_deg=angle,
                      flange_edge_thickness_mm=flange_thickness,
                      representation="Hex body, tapered plain flange and smooth basic minor-diameter bore")
    elif standard == CASTLE_NUT_STANDARD:
        crown_diameter = positive_mm(row["crown_diameter_mm"], "Crown diameter")
        base_height = positive_mm(row["base_height_mm"], "Hex body height")
        slot_width = positive_mm(row["slot_width_mm"], "Slot width")
        if not bore < crown_diameter <= width or base_height >= height or slot_width >= bore:
            raise ValueError("The slotted crown must fit over the hex body and leave slot teeth")
        overlap = base_height / 4
        slot_depth = height - base_height
        slot = f"box({2 * crown_diameter}, {slot_width}, {slot_depth + 1}, z0={base_height})"
        body = (
            f"cyl({radius:.16g}, {base_height}, segs=6, z0=0)"
            f" | union(cyl({crown_diameter / 2}, {slot_depth + overlap}, segs=64, "
            f"z0={base_height - overlap}))"
            f" | cut({slot}) | cut({slot} | rot(0,0,60)) | cut({slot} | rot(0,0,120))"
        )
        result.update(crown_diameter_mm=crown_diameter, base_height_mm=base_height,
                      slot_width_mm=slot_width, slot_count=6,
                      representation="Hex body, six-slot cylindrical crown and smooth minor-diameter bore")
    script = (
        'units("mm")\n'
        f'component = {body}'
        f' | cut(cyl({bore / 2:.16g}, {1.5 * height:.16g}, segs=64, z0={-height / 4:.16g}))\n'
    )
    result.update(bore_mm=bore, thickness_mm=height, datum="Lower bearing plane Z = 0 mm")
    return script, result


def o_ring(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    inside = positive_mm(row["inside_diameter_mm"], "Inside diameter")
    section = positive_mm(row["cross_section_diameter_mm"], "Cross-section diameter")
    inside_tolerance = positive_mm(row["inside_tolerance_mm"], "Inside diameter tolerance")
    section_tolerance = positive_mm(row["cross_section_tolerance_mm"], "Cross-section diameter tolerance")
    if inside <= inside_tolerance or section <= section_tolerance:
        raise ValueError("The dimensional tolerances must leave a positive bore and cross-section diameter")
    result.update(inside_diameter_mm=inside,
                  outside_diameter_mm=inside + 2 * section, cross_section_diameter_mm=section,
                  inside_tolerance_mm=inside_tolerance, cross_section_tolerance_mm=section_tolerance,
                  datum="Ring axis along Z, section centres at Z = 0 mm",
                  representation="Nominal free-state O-ring with circular cross-section")
    if "diameter_class" in dimensions:
        result["diameter_class"] = dimensions["diameter_class"]
    if "application" in dimensions:
        result["application"] = dimensions["application"]
    return f'units("mm")\ncomponent = torus({(inside + section) / 2},{section / 2},segs=96,rings=48)\n', result


def radial_shaft_seal(dimensions, size, design, compound):
    row, result = sourced_row(dimensions, RADIAL_SHAFT_SEAL_SERIES, size)
    if design not in dimensions["designs"] or compound not in dimensions["compounds"]:
        raise ValueError("The seal design and compound must be listed in the recipe")
    shaft = positive_mm(row["shaft_mm"], "Nominal shaft diameter")
    bore = positive_mm(row["housing_bore_mm"], "Nominal housing bore")
    width = positive_mm(row["width_mm"], "Nominal seal width")
    inner, outer = shaft / 2, bore / 2
    depth = positive_mm(outer - inner, "Available radial section")
    auxiliary = dimensions["designs"][design]["auxiliary_lip"]
    clearance = 0.04 * depth if auxiliary else None
    if auxiliary:
        air_lip = [(0.21, 0.22), (0.04, 0.13), (0.04, 0.05), (0.2, 0.08), (0.29, 0)]
    else:
        air_lip = [(0.29, 0)]
    # Section coordinates run radially out from the shaft and axially toward the oil.
    rubber_section = [(0.97, 0), (1, 0.05), (1, 0.94), (0.965, 1),
                      (0.82, 1), (0.76, 0.38), (0.43, 0.29), (0.22, 0.66),
                      (0.14, 0.76), (0, 0.70), (0.12, 0.55), (0.23, 0.32), *air_lip]
    insert_section = [(0.88, 0.1), (0.88, 0.87), (0.82, 0.87),
                      (0.82, 0.18), (0.38, 0.18), (0.38, 0.1)]
    rubber = [(inner + u * depth, v * width) for u, v in [*rubber_section, rubber_section[0]]]
    insert = [(inner + u * depth, v * width) for u, v in [*insert_section, insert_section[0]]]
    spring_centre = inner + 0.24 * depth
    spring_radius = min(0.065 * depth, 0.08 * width)
    spring_z = 0.69 * width
    materials = dimensions["compounds"][compound]
    result.update(design=design, compound=compound, materials=materials, diameter_mm=shaft,
                  outside_diameter_mm=bore, width_mm=width, iso_din_size=row["iso_din_size"],
                  auxiliary_lip=auxiliary, auxiliary_lip_radial_clearance_mm=clearance,
                  garter_spring_centre_diameter_mm=2 * spring_centre,
                  garter_spring_section_mm=2 * spring_radius, garter_spring_z_mm=spring_z,
                  datum="Air-side face Z = 0 mm, oil side along +Z",
                  representation="Radial shaft seal mounting dimensions with schematic sealing lips, insert and spring envelope")
    return (
        'units("mm")\n'
        f"steel_insert = revolve({insert},segs=96)\n"
        f"garter_spring = torus({spring_centre},{spring_radius},segs=96,rings=16) | move(0,0,{spring_z})\n"
        f"elastomer = revolve({rubber},segs=96) | cut(steel_insert)"
        f" | cut(torus({spring_centre},{1.07 * spring_radius},segs=96,rings=16) | move(0,0,{spring_z}))\n"
    ), result


def roller_chain_outline(pitch, height, straight):
    radius = height / 2
    left = [(radius * math.cos(angle), radius * math.sin(angle))
            for angle in (math.pi / 2 + i * math.pi / 16 for i in range(17))]
    right = [(pitch - x, -y) for x, y in left]
    if straight:
        return [*left, *right]
    waist = [(pitch * i / 8, radius * (1 - 0.18 * math.sin(math.pi * i / 8) ** 2))
             for i in range(1, 8)]
    return [*left, *((x, -y) for x, y in waist), *right, *reversed(waist)]


def sourced_chain_row(dimensions, size):
    standard = dimensions["standard"]
    if standard not in (ROLLER_CHAIN_SERIES,ANSI_CHAIN_SERIES):
        raise ValueError(f"Expected dimension data for {ROLLER_CHAIN_SERIES} or {ANSI_CHAIN_SERIES}")
    if standard == ANSI_CHAIN_SERIES and size not in dimensions["sizes"]:
        size = next((name for name,row in dimensions["sizes"].items() if row.get("ansi_designation")==size),size)
    row, result = sourced_row(dimensions,standard,size)
    if "ansi_designation" in row:
        result["ansi_designation"] = row["ansi_designation"]
    return row,result


def roller_chain(dimensions, size, links, start_link):
    row, result = sourced_chain_row(dimensions,size)
    if type(links) is not int or links < 1:
        raise ValueError("The chain requires at least one complete link")
    if start_link not in ("inner", "outer"):
        raise ValueError("The initial link must be inner or outer")
    pitch = positive_mm(row["pitch_mm"], "Longitudinal pitch")
    has_rollers = "roller_diameter_mm" in row
    contact_diameter = row["roller_diameter_mm"] if has_rollers else row["bush_outside_diameter_mm"]
    contact = positive_mm(contact_diameter,"Sprocket contact diameter")/2
    pin = positive_mm(row["pin_diameter_mm"], "Pin diameter") / 2
    span = positive_mm(row["inner_width_mm"], "Width between inner plates")
    inner_plate = positive_mm(row["inner_plate_thickness_mm"], "Inner plate thickness")
    outer_plate = positive_mm(row["outer_plate_thickness_mm"], "Outer plate thickness")
    pin_length = positive_mm(row["pin_length_mm"], "Overall riveted pin length")
    height = positive_mm(row["plate_height_mm"], "Inner plate height")
    strands = row["strands"]
    transverse = positive_mm(row["transverse_pitch_mm"], "Transverse pitch") if strands > 1 else 0
    side_gap = 0.02 * min(inner_plate, outer_plate)
    radial_gap = 0.02 * (contact - pin)
    bush = pin + 0.45 * (contact - pin) if has_rollers else contact
    if not pin < bush <= contact or 2 * bush >= height:
        raise ValueError("The roller and side plate must contain the selected bush section")
    positions = [(i - (strands - 1) / 2) * transverse for i in range(strands)]
    inboard = span / 2 + inner_plate + side_gap
    outer_faces = [positions[0] - inboard - outer_plate, positions[-1] + inboard]
    if strands > 1:
        if transverse <= 2 * inboard + outer_plate:
            raise ValueError("Transverse pitch must leave room for the intermediate outer plates")
        outer_faces.extend((left + right) / 2 - outer_plate / 2 for left, right in zip(positions, positions[1:]))
    if max(abs(outer_faces[0]), outer_faces[1] + outer_plate) > pin_length / 2:
        raise ValueError("The catalogue pin length must span the two outside plates")
    straight = row["straight_side_plates"]
    sections = {
        "inner": (roller_chain_outline(pitch, height, straight), bush),
        "outer": (roller_chain_outline(pitch, height * 0.94, straight), pin),
    }
    holes = {}
    for kind, (_, radius) in sections.items():
        holes[kind] = [[(x + radius * math.cos(math.tau * i / 48), radius * math.sin(math.tau * i / 48))
                        for i in range(48)] for x in (0, pitch)]
    script = ['units("mm")\n']
    counts = dict(inner_plates=0, outer_plates=0, bushes=0, rollers=0, pins=0)
    for index in range(links):
        x0 = index * pitch
        inner_link = (index % 2 == 0) == (start_link == "inner")
        kind = "inner" if inner_link else "outer"
        outline, _ = sections[kind]
        if inner_link:
            faces = [centre + offset for centre in positions for offset in (-span / 2 - inner_plate, span / 2)]
            thickness = inner_plate
        else:
            faces = outer_faces
            thickness = outer_plate
        for z0 in faces:
            name = f"{kind}_plate_{counts[kind + '_plates']}"
            script.append(f"{name} = extrude2d({outline},{z0},{z0 + thickness},holes={holes[kind]}) | move({x0},0,0)\n")
            counts[kind + "_plates"] += 1
        if inner_link:
            for x in (x0, x0 + pitch):
                for centre in positions:
                    bush_z = centre - span / 2 - inner_plate
                    bush_length = span + 2 * inner_plate
                    roller_z = centre - span / 2 + side_gap
                    roller_length = span - 2 * side_gap
                    parts = [("bush",bush,pin+radial_gap,bush_z,bush_length)]
                    if has_rollers:
                        parts.append(("roller",contact,bush+radial_gap,roller_z,roller_length))
                    for part, r_out, r_in, z0, length in parts:
                        plural = "bushes" if part == "bush" else "rollers"
                        name = f"{part}_{counts[plural]}"
                        script.append(
                            f"{name} = cyl({r_out},{length},segs=48,z0={z0})"
                            f" | cut(cyl({r_in},{length + 2},segs=48,z0={z0 - 1})) | move({x},0,0)\n"
                        )
                        counts[plural] += 1
        else:
            for x in (x0, x0 + pitch):
                script.append(f"pin_{counts['pins']} = cyl({pin},{pin_length},segs=48,z0={-pin_length / 2}) | move({x},0,0)\n")
                counts["pins"] += 1
    representation = ("Straight alternating roller chain links with separate plates, pins, bushes and rollers" if has_rollers
                      else "Straight alternating bush chain links with separate plates, pins and sprocket-contact bushes")
    result.update(strands=strands, link_count=links, start_link=start_link, pitch_mm=pitch,
                  centre_span_mm=links * pitch, transverse_pitch_mm=transverse if strands > 1 else None,
                  roller_diameter_mm=2*contact if has_rollers else None, pin_diameter_mm=2 * pin, pin_length_mm=pin_length,
                  inner_width_mm=span, plate_height_mm=height, inner_plate_thickness_mm=inner_plate,
                  outer_plate_thickness_mm=outer_plate, bush_diameter_mm=2 * bush,
                  straight_side_plates=straight, part_counts=counts,
                  datum="Pins along Z, chain pitch line along +X from the first pin axis",
                  representation=representation)
    return "".join(script), result


def sprocket_tooth_outline(pitch, roller, teeth, tip, pitch_radius):
    root = pitch_radius - roller / 2
    seating_radius = 0.505 * roller
    flank_radius = 0.12 * roller * (teeth + 2)
    seat_centre_y = root + seating_radius
    half_seating_angle = math.radians(140 - 90 / teeth) / 2
    normal_x, normal_y = math.sin(half_seating_angle), -math.cos(half_seating_angle)
    flank_x = (seating_radius + flank_radius) * normal_x
    flank_y = seat_centre_y + (seating_radius + flank_radius) * normal_y
    tangent_angle = math.atan2(-normal_y, -normal_x)
    centre_radius = math.hypot(flank_x, flank_y)
    centre_angle = math.atan2(flank_y, flank_x)
    cosine = (tip ** 2 - centre_radius ** 2 - flank_radius ** 2) / (2 * centre_radius * flank_radius)
    if not -1 <= cosine <= 1:
        raise ValueError("The tip diameter must intersect the tooth flank")
    offset = math.acos(cosine)
    travel = min((tangent_angle - centre_angle - offset) % math.tau,
                 (tangent_angle - centre_angle + offset) % math.tau)
    arc_steps = 6
    right_side = [(seating_radius * math.sin(angle), seat_centre_y - seating_radius * math.cos(angle))
                  for angle in (half_seating_angle * i / arc_steps for i in range(arc_steps + 1))]
    right_side.extend((flank_x + flank_radius * math.cos(angle), flank_y + flank_radius * math.sin(angle))
                      for angle in (tangent_angle - travel * i / arc_steps for i in range(1, arc_steps + 1)))
    tip_half_gap = math.atan2(*right_side[-1])
    sector = math.tau / teeth
    if not 0 < tip_half_gap < sector / 2 or not 0 < travel < math.pi / 2:
        raise ValueError("The tooth flanks must leave material at the tip")
    tooth_sector = [*((-x, y) for x, y in reversed(right_side[1:])), *right_side]
    tooth_sector.extend((tip * math.sin(angle), tip * math.cos(angle))
                        for angle in (tip_half_gap + (sector - 2 * tip_half_gap) * i / 5 for i in range(1, 5)))
    outline = []
    for i in range(teeth):
        sine, cosine = math.sin(i * sector), math.cos(i * sector)
        outline.extend((x * cosine + y * sine, y * cosine - x * sine) for x, y in tooth_sector)
    return outline


def sprocket_mesh(outline, bore, strands, transverse, width, shroud, relief_start, side_radius, profile_steps=6):
    columns = []
    vertices = []
    centres = {}
    for x, y in outline:
        outer = math.hypot(x, y)
        direction_x, direction_y = x / outer, y / outer
        indices = []
        local = {}

        def append_vertex(radius, z):
            # Share the axial cap vertices and collapse rings where relief has zero depth.
            cache = centres if radius == 0 else local
            key = (radius, z)
            if key not in cache:
                vertices.append(f"v {radius * direction_x:.12g} {radius * direction_y:.12g} {z:.12g}\n")
                cache[key] = len(vertices)
            indices.append(cache[key])

        for strand in range(strands):
            centre = (strand - (strands - 1) / 2) * transverse
            for side, inner in ((-1, bore if strand == 0 else shroud),
                                (1, bore if strand == strands - 1 else shroud)):
                knee = min(outer, max(inner, relief_start))
                radii = [inner, *(knee + (outer - knee) * i / profile_steps for i in range(profile_steps + 1))]
                if side == 1:
                    radii.reverse()
                for radius in radii:
                    delta = max(0, radius - relief_start)
                    relief = side_radius - math.sqrt(side_radius ** 2 - delta ** 2)
                    append_vertex(radius, centre + side * (width / 2 - relief))
        columns.append(indices)
    faces = []
    for left, right in zip(columns, columns[1:] + columns[:1]):
        for j in range(len(left)):
            k = (j + 1) % len(left)
            face = list(dict.fromkeys((left[j], left[k], right[k], right[j])))
            if len(face) >= 3:
                faces.append("f " + " ".join(map(str, face)) + "\n")
    return "".join(vertices) + "".join(faces)


def roller_chain_sprocket(dimensions, size, teeth, bore, tip_diameter=None):
    row, result = sourced_chain_row(dimensions,size)
    if type(teeth) is not int or not 9 <= teeth <= 150:
        raise ValueError("ISO 606 specifies sprockets with 9 to 150 teeth")
    if type(bore) not in (int, float) or not math.isfinite(bore) or bore < 0:
        raise ValueError("The finished bore must be non-negative")
    pitch = positive_mm(row["pitch_mm"], "Longitudinal pitch")
    has_rollers = "roller_diameter_mm" in row
    contact_diameter = row["roller_diameter_mm"] if has_rollers else row["bush_outside_diameter_mm"]
    roller = positive_mm(contact_diameter,"Sprocket contact diameter")
    inner_width = positive_mm(row["inner_width_mm"], "Width between inner plates")
    plate_height = positive_mm(row["plate_height_mm"], "Inner plate height")
    strands = row["strands"]
    transverse = positive_mm(row["transverse_pitch_mm"], "Transverse pitch") if strands > 1 else 0
    half_sector = math.pi / teeth
    pitch_radius = pitch / (2 * math.sin(half_sector))
    root = pitch_radius - roller / 2
    tip_min = pitch_radius + ((1 - 1.6 / teeth) * pitch - roller) / 2
    tip_max = pitch_radius + (1.25 * pitch - roller) / 2
    tip = (tip_min + tip_max) / 2 if tip_diameter is None else positive_mm(tip_diameter, "Tip diameter") / 2
    if not tip_min <= tip <= tip_max:
        raise ValueError(f"Tip diameter for this sprocket must be {2 * tip_min:.6g} to {2 * tip_max:.6g} mm")
    tooth_width = ((0.93 if pitch <= 12.7 else 0.95) - (0.02 if strands > 1 else 0)) * inner_width
    wheel_width = (strands - 1) * transverse + tooth_width
    side_relief = 0.13 * pitch
    relief_start = tip - math.sqrt(side_relief * (2 * pitch - side_relief))
    if side_relief >= tooth_width / 2:
        raise ValueError("The selected tooth relief must leave an axial tip land")
    shroud = None
    bore_limit = root
    if strands > 1:
        shroud = (pitch / math.tan(half_sector) - 1.04 * plate_height - 0.76) / 2
        shroud = min(shroud, relief_start - 0.01 * pitch)
        bore_limit = shroud
    if not bore / 2 < bore_limit:
        raise ValueError(f"The bore must be smaller than {2 * bore_limit:.6g} mm to leave a continuous rim")
    outline = sprocket_tooth_outline(pitch, roller, teeth, tip, pitch_radius)
    mesh = sprocket_mesh(outline, bore / 2, strands, transverse, tooth_width, shroud, relief_start, pitch)
    if mesh.count("\nf ") > 200_000:
        # Native Sculta's OBJ face limit can be reached by large three-strand wheels.
        mesh = sprocket_mesh(outline,bore/2,strands,transverse,tooth_width,shroud,relief_start,pitch,profile_steps=5)
        result["tooth_side_arc_segments"] = 5
    if not has_rollers:
        result["bush_outside_diameter_mm"] = roller
    result.update(teeth=teeth, strands=strands, pitch_mm=pitch, roller_diameter_mm=roller if has_rollers else None,
                  bore_mm=bore, bore_tolerance="H8" if bore else None, pitch_diameter_mm=2 * pitch_radius,
                  root_diameter_mm=2 * root, tip_diameter_mm=2 * tip, tip_diameter_limits_mm=[2 * tip_min, 2 * tip_max],
                  tooth_width_mm=tooth_width, overall_width_mm=wheel_width, transverse_pitch_mm=row["transverse_pitch_mm"],
                  shroud_diameter_mm=2 * shroud if shroud is not None else None,
                  seating_radius_mm=0.505 * roller, seating_angle_deg=140 - 90 / teeth,
                  tooth_flank_radius_mm=0.12 * roller * (teeth + 2), side_relief_mm=side_relief,
                  tooth_side_radius_mm=pitch, datum="Sprocket axis along Z, centered at Z = 0 mm",
                  representation=("Type A roller-chain sprocket with ISO 606 minimum tooth gap and nominal tooth-side relief"
                                  if has_rollers else "Type A bush-chain sprocket with ISO 606 minimum tooth gap and nominal tooth-side relief"))
    return mesh, result


def v_belt_pulley(dimensions, size, diameter, grooves, bore, face_margin=None):
    row, result = sourced_row(dimensions, V_BELT_PULLEY_STANDARD, size)
    if diameter not in row["datum_diameters_mm"]:
        raise ValueError(f"{size} requires a preferred datum diameter from the recipe")
    if not 1 <= grooves <= 64:
        raise ValueError("Choose 1 to 64 grooves")
    datum_width = positive_mm(row["datum_width_mm"], "Groove datum width")
    rim = positive_mm(row["rim_above_datum_mm"], "Rim above datum")
    depth = positive_mm(row["groove_below_datum_mm"], "Groove depth below datum")
    spacing = positive_mm(row["groove_spacing_mm"], "Groove centre spacing")
    minimum_margin = positive_mm(row["min_face_margin_mm"], "Minimum face margin")
    margin = minimum_margin if face_margin is None else positive_mm(face_margin, "Face margin")
    if margin < minimum_margin:
        raise ValueError(f"{size} requires a face margin of at least {minimum_margin:g} mm")
    small_angle, large_angle = row["angles_deg"]
    angle = small_angle if diameter <= row["angle_transition_diameter_mm"] else large_angle
    slope = math.tan(math.radians(angle / 2))
    mouth_half = datum_width / 2 + slope * rim
    root_half = datum_width / 2 - slope * depth
    outer = diameter / 2 + rim
    root = diameter / 2 - depth
    if not math.isfinite(bore) or not 0 <= bore / 2 < root:
        raise ValueError(f"Bore diameter must be nonnegative and below the {2 * root:g} mm groove root diameter")
    if not 0 < root_half < mouth_half < min(margin, spacing / 2):
        raise ValueError("The grooves must leave material at the sides and between successive grooves")
    face_width = 2 * margin + (grooves - 1) * spacing
    end = face_width / 2
    profile = [(bore / 2, -end), (outer, -end)]
    for i in range(grooves):
        z = (i - (grooves - 1) / 2) * spacing
        profile.extend([(outer, z - mouth_half), (root, z - root_half),
                        (root, z + root_half), (outer, z + mouth_half)])
    profile += [(outer, end), (bore / 2, end)]
    if bore:
        profile.append(profile[0])
    result.update(
        datum_diameter_mm=diameter, datum_diameter_tolerance_percent=.8, groove_datum_width_mm=datum_width,
        groove_angle_deg=angle, groove_angle_tolerance_deg=.5, groove_count=grooves,
        groove_spacing_mm=spacing, groove_spacing_tolerance_mm=row["groove_spacing_tolerance_mm"],
        total_spacing_tolerance_mm=row["total_spacing_tolerance_mm"],
        between_groove_diameter_max_mm=row["between_groove_diameter_max_mm"],
        rim_above_datum_mm=rim, groove_below_datum_mm=depth, groove_depth_mm=rim + depth,
        groove_mouth_width_mm=2 * mouth_half, groove_root_width_mm=2 * root_half,
        face_margin_mm=margin, overall_width_mm=face_width, outside_diameter_mm=2 * outer,
        root_diameter_mm=2 * root, bore_mm=bore,
        datum="Pulley axis along Z, centered at Z = 0 mm",
        representation="Solid V-groove pulley with nominal flanks, flat groove roots and a plain or blank bore",
    )
    return f'units("mm")\ncomponent = revolve({profile}, segs=128)\n', result


def v_ribbed_pulley(dimensions, size, diameter, grooves, bore, face_margin=None):
    row, result = sourced_row(dimensions, V_RIBBED_PULLEY_STANDARD, size)
    diameter = positive_mm(diameter, "Effective diameter")
    minimum_diameter = positive_mm(row["minimum_effective_diameter_mm"], "Minimum effective diameter")
    if diameter < minimum_diameter:
        raise ValueError(f"{size} requires an effective diameter of at least {minimum_diameter:g} mm")
    if not 1 <= grooves <= 32:
        raise ValueError("Choose 1 to 32 grooves")
    pitch = positive_mm(row["groove_pitch_mm"], "Groove pitch")
    tip_radius = positive_mm(row["transition_radius_mm"], "Transition radius")
    bottom_radius = positive_mm(row["maximum_bottom_radius_mm"], "Groove bottom radius")
    ball_diameter = positive_mm(row["checking_ball_diameter_mm"], "Checking ball diameter")
    gauge_diameter = diameter + positive_mm(row["diameter_over_balls_offset_mm"], "Gauge diameter offset")
    min_margin = positive_mm(row["min_face_margin_mm"], "Minimum face margin")
    margin = min_margin if face_margin is None else positive_mm(face_margin, "Face margin")
    if margin < min_margin:
        raise ValueError(f"{size} requires a face margin of at least {min_margin:g} mm")
    half_angle = math.radians(20)
    inverse_sine = 1 / math.sin(half_angle)
    # A ball tangent to both straight flanks fixes the virtual sharp groove apex.
    apex = (gauge_diameter - ball_diameter * (1 + inverse_sine)) / 2
    bottom_centre = apex + bottom_radius * inverse_sine
    transition_centre = apex + pitch / (2 * math.tan(half_angle)) - tip_radius * inverse_sine
    root = bottom_centre - bottom_radius
    outside = transition_centre + tip_radius
    gauge_to_outside = gauge_diameter - 2 * outside
    if not 0 <= gauge_to_outside <= row["max_diameter_over_balls_to_outside_mm"]:
        raise ValueError("The chosen pulley crest must fit within the gauge clearance")
    if not math.isfinite(bore) or not 0 <= bore / 2 < root:
        raise ValueError(f"Bore diameter must be nonnegative and below the {2 * root:g} mm groove root diameter")
    tangent = math.pi / 2 - half_angle
    arc = [(math.sin(tangent * i / 4), math.cos(tangent * i / 4)) for i in range(-4, 5)]
    width = 2 * margin + (grooves - 1) * pitch
    end = width / 2
    profile = [(bore / 2, -end), (outside, -end)]
    for i in range(grooves + 1):
        crest = (i - grooves / 2) * pitch
        # The end faces extend from half-crests so the belt sees the same flank on every groove.
        used_arc = arc[4:] if i == 0 else arc[:5] if i == grooves else arc
        profile.extend((transition_centre + tip_radius * radial, crest + tip_radius * axial)
                       for axial, radial in used_arc)
        if i < grooves:
            groove = crest + pitch / 2
            profile.extend((bottom_centre - bottom_radius * radial, groove + bottom_radius * axial)
                           for axial, radial in arc)
    profile += [(outside, end), (bore / 2, end)]
    if bore:
        profile.append(profile[0])
    result.update(
        designation=f"P{grooves}{size}{diameter:g}", effective_diameter_mm=diameter,
        outside_diameter_mm=2 * outside, root_diameter_mm=2 * root, bore_mm=bore,
        groove_count=grooves, groove_pitch_mm=pitch, groove_pitch_tolerance_mm=row["groove_pitch_tolerance_mm"],
        groove_total_pitch_tolerance_mm=.3, groove_angle_deg=40, groove_angle_tolerance_deg=.5,
        transition_radius_mm=tip_radius, transition_radius_tolerance_mm=row["transition_radius_tolerance_mm"],
        groove_bottom_radius_mm=bottom_radius, checking_ball_diameter_mm=ball_diameter,
        gauge_diameter_mm=gauge_diameter, gauge_to_outside_diameter_mm=gauge_to_outside,
        face_margin_mm=margin, overall_width_mm=width, datum="Pulley axis along Z, centered at Z = 0 mm",
        representation="Industrial V-ribbed pulley with tangent rounded crests and groove roots",
    )
    return f'units("mm")\ncomponent = revolve({profile}, segs=128)\n', result


def belt_capsule_mesh(profile, centre_distance):
    # Each cross-section follows the exact radial normal of a semicircle or the straight-span normal.
    # The two ends of each semicircle are distinct from the ends of the opposite semicircle.
    stations = []
    for sign, start in ((1, -math.pi / 2), (-1, math.pi / 2)):
        for i in range(49):
            angle = start + math.pi * i / 48
            stations.append((sign * centre_distance / 2, math.cos(angle), math.sin(angle)))
    vertices = [
        f"v {centre + radius * nx:.12g} {radius * ny:.12g} {z:.12g}\n"
        for centre, nx, ny in stations
        for radius, z in profile
    ]
    count = len(profile)
    faces = []
    for i in range(len(stations)):
        start = i * count + 1
        next_start = ((i + 1) % len(stations)) * count + 1
        for j in range(count):
            k = (j + 1) % count
            faces.append(f"f {start + j} {next_start + j} {next_start + k} {start + k}\n")
    return "".join(vertices + faces)


def v_ribbed_belt(dimensions, size, length, ribs, mounted_diameter=None):
    row, result = sourced_row(dimensions, V_RIBBED_PULLEY_STANDARD, size)
    length = positive_mm(length, "Effective length")
    if not row["minimum_length_exclusive_mm"] < length <= row["maximum_length_mm"]:
        raise ValueError(f"{size} requires an effective length over {row['minimum_length_exclusive_mm']} "
                         f"and up to {row['maximum_length_mm']} mm")
    if not 1 <= ribs <= 32:
        raise ValueError("Choose 1 to 32 ribs")
    pitch = positive_mm(row["rib_pitch_mm"], "Rib pitch")
    tip_radius = positive_mm(row["tip_radius_mm"], "Rib tip radius")
    root_radius = positive_mm(row["groove_root_radius_mm"], "Rib bottom radius")
    height = positive_mm(row["reference_height_mm"], "Nominal belt height")
    ball_diameter = positive_mm(row["checking_ball_diameter_mm"], "Checking ball diameter")
    balls_offset = positive_mm(row["diameter_over_balls_offset_mm"], "Gauge diameter offset")
    positive_deviation = next(tolerance for maximum, tolerance in dimensions["length_tolerance_bands_mm"]
                              if length <= maximum)
    centre_distance = None
    if mounted_diameter is None:
        effective_radius = length / math.tau
    else:
        mounted_diameter = positive_mm(mounted_diameter, "Pulley effective diameter")
        if mounted_diameter < row["minimum_pulley_effective_diameter_mm"]:
            raise ValueError(f"Pulley effective diameter is below the minimum for {size}")
        effective_radius = mounted_diameter / 2
        centre_distance = (length - math.pi * mounted_diameter) / 2
        if centre_distance < mounted_diameter:
            raise ValueError("The chosen length and equal pulley diameters must leave space between the pulleys")
    half_angle = math.radians(20)
    inverse_sine = 1 / math.sin(half_angle)
    clearance = .04
    apex = effective_radius + (balls_offset - ball_diameter * (1 + inverse_sine)) / 2 + clearance
    tip_centre = apex + tip_radius * inverse_sine
    root_centre = apex + pitch / (2 * math.tan(half_angle)) - root_radius * inverse_sine
    inner, outer = tip_centre - tip_radius, tip_centre - tip_radius + height
    if not 0 < inner < root_centre + root_radius < outer:
        raise ValueError("The nominal rib shape must leave a belt backing")
    tangent = math.pi / 2 - half_angle
    arc = [(math.sin(tangent * i / 4), math.cos(tangent * i / 4)) for i in range(-4, 5)]
    width = ribs * pitch
    profile = [(outer, -width / 2), (outer, width / 2)]
    for i in range(ribs + 1):
        root = (ribs / 2 - i) * pitch
        used_arc = arc[4:] if i == 0 else arc[:5] if i == ribs else arc
        profile.extend((root_centre + root_radius * radial, root - root_radius * axial)
                       for axial, radial in used_arc)
        if i < ribs:
            tip = root - pitch / 2
            profile.extend((tip_centre - tip_radius * radial, tip - tip_radius * axial)
                           for axial, radial in arc)
    result.update(
        designation=f"{ribs}{size}{length:g}", effective_length_mm=length, rib_count=ribs, rib_pitch_mm=pitch,
        width_mm=width, belt_height_mm=height, rib_angle_deg=40, rib_tip_radius_mm=tip_radius,
        rib_bottom_radius_mm=root_radius, effective_length_deviation_mm=[-2 * positive_deviation, positive_deviation],
        fixture_circumferences_mm=row["fixture_circumferences_mm"],
        measuring_force_per_rib_n=row["measuring_force_per_rib_n"], seating_clearance_mm=clearance,
        effective_path_diameter_mm=2 * effective_radius, pulley_centre_distance_mm=centre_distance,
        inner_wrap_radius_mm=inner, outer_wrap_radius_mm=outer,
        datum="Belt width along Z, loop centred at X = Y = Z = 0 mm",
        representation="Nominal V-ribbed belt with a circular free loop or an equal-pulley layout",
    )
    if centre_distance is not None:
        return None, belt_capsule_mesh(profile, centre_distance), result
    return f'units("mm")\ncomponent = revolve({profile + profile[:1]}, segs=128)\n', None, result


def timing_belt_cut_edge(tooth, pitch, length, phase):
    domain = [(x+(i+.5+phase)*pitch, y)
              for i in range(-2, math.ceil(length/pitch)+1) for x,y in tooth]
    stations = [x for x,_ in domain]

    def at(x):
        i = bisect_left(stations,x)
        x0,y0 = domain[i-1]
        x1,y1 = domain[i]
        return x, y0+(y1-y0)*(x-x0)/(x1-x0)

    return [at(0), *((x,y) for x,y in domain if 1e-10 < x < length-1e-10), at(length)]


def open_timing_belt(dimensions, size, width, length=None, teeth=None, layout="single", height=None):
    row, result = sourced_row(dimensions, OPEN_TIMING_BELT_STANDARD, size)
    if layout not in ("single", "double-aligned", "double-staggered"):
        raise ValueError("Choose single, double-aligned or double-staggered teeth")
    pitch = row["pitch_mm"]
    width = positive_mm(width, "Belt width")
    if width not in row["widths_mm"]:
        raise ValueError(f"{size} permits nominal widths of {', '.join(map(str,row['widths_mm']))} mm")
    if teeth is not None:
        if length is not None or not isinstance(teeth,int) or teeth < 1:
            raise ValueError("Specify a positive whole number of pitches or a cut length")
        length = pitch*teeth
    length = positive_mm(length, "Cut length")
    tooth_height = row["tooth_height_mm"]
    double = layout != "single"
    if double:
        allowed_heights = [row["double_sided_height_mm"]]
        if allowed_heights[0] is None:
            raise ValueError(f"{size} has no double-sided height in ISO 17396")
    else:
        allowed_heights = row["single_sided_height_options_mm"]
    height = allowed_heights[0] if height is None else positive_mm(height, "Overall belt height")
    if height not in allowed_heights:
        raise ValueError(f"{size} permits overall heights of {', '.join(map(str,allowed_heights))} mm for {layout}")
    thickness = height - (2 if double else 1)*tooth_height
    if thickness <= 0:
        raise ValueError(f"{size} overall height must leave positive backing thickness")

    angle = row["tooth_angle_deg"]
    taper = tooth_height*math.tan(math.radians(angle/2))
    half_width = row["tooth_width_mm"]/2
    if row["tooth_width_reference"] == "root":
        root, head = half_width, half_width-taper
    else:
        root, head = half_width+taper, half_width
    if not 0 < head < root < pitch/2:
        raise ValueError(f"{size} tooth dimensions must leave room between pitches")
    rr, ra = row["root_radius_mm"], row["head_radius_mm"]
    outline = [(-pitch/2,0), (-root,0), (-head,tooth_height), (head,tooth_height), (root,0), (pitch/2,0)]
    tooth = filleted_outline(outline, (0,rr,ra,ra,rr,0), steps=8)[1:-1]
    bottom = [(x,-z) for x,z in timing_belt_cut_edge(tooth,pitch,length,0)]
    if double:
        phase = .5 if layout == "double-staggered" else 0
        top = [(x,thickness+z) for x,z in timing_belt_cut_edge(tooth,pitch,length,phase)]
    else:
        top = [(0,thickness),(length,thickness)]
    outline = bottom + top[::-1]
    result.update(
        layout=layout, pitch_mm=pitch, cut_length_mm=length, pitch_count=length/pitch, nominal_width_mm=width,
        width_tolerance_mm=row["width_tolerance_mm"], overall_height_mm=height, backing_thickness_mm=thickness,
        tooth_height_mm=tooth_height, tooth_angle_deg=angle, nominal_root_width_mm=2*root,
        nominal_head_width_mm=2*head, root_radius_mm=rr, head_radius_mm=ra,
        width_table_source_url=dimensions["width_table_source_url"],
        datum="Cut length along X, width centred on Y = 0 mm, lower tooth roots at Z = 0 mm",
        representation="Straight open-ended synchronous belt cut with rounded nominal teeth",
    )
    return f'units("mm")\ncomponent = extrude2d({outline}, {-width/2}, {width/2}) | rot(90, 0, 0)\n', result


def profile_g_tooth(scale, start, depth, tip_chord, root_radius, width_scale=1):
    def flank_height(u):
        return depth-scale*(math.acosh(scale/u)-math.sqrt(max(0, 1-(u/scale)**2)))

    def normal_z(u):
        if width_scale == 1:
            return u/scale
        return u*width_scale/math.hypot(u*width_scale, math.sqrt(max(0,scale**2-u**2)))

    # Locate the point where a circle tangent to the root plane also touches the flank.
    lower, upper = start, scale
    for _ in range(48):
        u = (lower+upper)/2
        if flank_height(u)+root_radius*normal_z(u) < root_radius:
            lower = u
        else:
            upper = u
    u = (lower+upper)/2
    root_end_angle = -math.asin(normal_z(u))
    centre_x = (u-scale)*width_scale-tip_chord/2-root_radius*math.cos(root_end_angle)
    angles = (-math.pi/2+(root_end_angle+math.pi/2)*i/8 for i in range(8))
    rounded = [(centre_x+root_radius*math.cos(angle), root_radius*(1+math.sin(angle))) for angle in angles]
    flank = [((x-scale)*width_scale-tip_chord/2,flank_height(x)) for x in
             (u+(scale-u)*i/24 for i in range(25))]
    return rounded + flank


def circular_timing_edge(size, teeth, root, depth, chord, left, direction=-1, phase=0):
    tip = root+direction*depth
    if tip <= chord/2:
        raise ValueError(f"{size} requires more teeth to fit the tip chord around the belt axis")
    if any(abs(x) >= root+direction*z for x,z in left):
        raise ValueError(f"{size} tooth profile does not fit the selected pitch radius")
    left_edge = [(math.asin(x/(root+direction*z)),root+direction*z) for x,z in left]
    half_sector = math.pi/teeth
    root_angle = left_edge[0][0]
    if any(not -half_sector < a <= 0 for a,_ in left_edge):
        raise ValueError(f"{size} requires more teeth to preserve pitch clearance")
    tip_angle = -left_edge[-1][0]
    land_angles = [-half_sector+(root_angle+half_sector)*i/4 for i in range(4)]
    tip_arc = [(-tip_angle+2*tip_angle*i/8,tip) for i in range(1,8)] if chord else []
    mirror = left_edge if chord else left_edge[:-1]
    sector = ([(a,root) for a in land_angles] + left_edge + tip_arc
              + [(-a,r) for a,r in reversed(mirror)]
              + [(-a,root) for a in reversed(land_angles[1:])])
    return [(r*math.cos((i+phase)*2*half_sector+a),r*math.sin((i+phase)*2*half_sector+a))
            for i in range(teeth) for a,r in sector]


def profile_g_belt(dimensions, size, teeth, width):
    row, result = sourced_row(dimensions, PROFILE_G_BELT_STANDARD, size)
    if not isinstance(teeth, int) or teeth < 3:
        raise ValueError("A circular belt requires a whole number of at least three teeth")
    width = positive_mm(width, "Belt width")
    width_key = f"{width:g}"
    if width_key not in row["width_tolerances_mm"]:
        raise ValueError(f"{size} permits nominal widths of {', '.join(row['width_tolerances_mm'])} mm")
    pitch = row["pitch_mm"]
    length = teeth*pitch
    pitch_radius = length/math.tau
    root = pitch_radius-row["pitch_line_differential_mm"]
    depth = row["tooth_height_mm"]
    height = row["whole_height_mm"]
    tip, outer = root-depth, root+height-depth
    chord = row["tip_chord_mm"]
    left = profile_g_tooth(row["curve_scale_mm"], row["flank_start_coordinate_mm"], depth, chord, row["root_radius_mm"])
    bore = circular_timing_edge(size,teeth,root,depth,chord,left)
    segments = max(128,8*teeth)
    circumference = [math.tau*i/segments for i in range(segments)]
    back = [(outer*math.cos(a),outer*math.sin(a)) for a in circumference]
    width_band = 0 if length <= 840 else 1 if length <= 1680 else 2
    result.update(
        teeth=teeth, pitch_mm=pitch, nominal_pitch_length_mm=length, pitch_diameter_mm=2*pitch_radius,
        root_circle_diameter_mm=2*root, tip_circle_diameter_mm=2*tip, outside_diameter_mm=2*outer,
        width_mm=width, width_tolerance_mm=row["width_tolerances_mm"][width_key][width_band],
        belt_height_mm=height, tooth_height_mm=depth, root_radius_mm=row["root_radius_mm"],
        nominal_root_reference_width_mm=row["root_reference_width_mm"], tip_chord_mm=chord,
        pitch_line_differential_mm=row["pitch_line_differential_mm"],
        width_table_source_url=dimensions["width_table_source_url"],
        datum="Circular belt axis along Z, width centred on Z = 0 mm",
        representation="Endless profile G synchronous belt with circular tip arcs and calculated flanks",
    )
    return f'units("mm")\ncomponent = extrude2d({back}, {-width/2}, {width/2}, holes={[bore]})\n', result


def timing_pulley_solids(outline, width, bore, flanges, flange_dimensions, minimum_guide_diameter):
    bore_angles = [math.tau*i/128 for i in range(128)]
    holes = [[(bore/2*math.cos(a),bore/2*math.sin(a)) for a in bore_angles]] if bore else []
    lines = ['units("mm")', f"Pulley = extrude2d({outline}, {-width/2}, {width/2}, holes={holes})"]
    flange_diameter = flange_thickness = None
    if flanges:
        flange_diameter, flange_thickness = (positive_mm(value,label) for value,label in
                                            zip(flange_dimensions,("Guide flange diameter","Guide flange thickness"),strict=True))
        if flange_diameter < minimum_guide_diameter:
            raise ValueError(f"Guide flange diameter must be at least {minimum_guide_diameter:.9g} mm")
        r = flange_diameter/2
        for side in (-1,1) if flanges == 2 else (-1,):
            low,high = sorted((side*width/2,side*(width/2+flange_thickness)))
            section = [(bore/2,low),(r,low),(r,high),(bore/2,high),(bore/2,low)]
            label = "Guide_left" if side == -1 else "Guide_right"
            lines.append(f"{label} = revolve({section}, segs=128)")
    return '\n'.join(lines)+'\n', flange_diameter, flange_thickness


def profile_g_pulley(dimensions, size, teeth, nominal_width, bore, face_width=None, flanges=0, flange_dimensions=None):
    row, result = sourced_row(dimensions, PROFILE_G_PULLEY_STANDARD, size)
    if not isinstance(teeth, int):
        raise ValueError("Specify a whole number of pulley grooves")
    groove = next((entry for entry in row["groove_ranges"] if teeth >= entry["minimum_teeth"]
                   and (entry["maximum_teeth"] is None or teeth <= entry["maximum_teeth"])), None)
    if groove is None:
        raise ValueError(f"{size} has no Table 6 groove profile for {teeth} teeth")
    if flanges not in (0,1,2) or bool(flanges) != (flange_dimensions is not None):
        raise ValueError("Choose zero, one or two guide flanges. Supply a diameter and thickness when using flanges")
    width_key = f"{positive_mm(nominal_width,'Nominal pulley width'):g}"
    if width_key not in row["minimum_face_widths_mm"]:
        raise ValueError(f"{size} permits nominal widths of {', '.join(row['minimum_face_widths_mm'])} mm")
    minimum_width = row["minimum_face_widths_mm"][width_key][0 if flanges == 2 else 1]
    width = minimum_width if face_width is None else positive_mm(face_width, "Pulley face width")
    if width < minimum_width:
        raise ValueError(f"{size} requires a face width of at least {minimum_width:g} mm")
    pitch = row["pitch_mm"]
    pitch_radius = teeth*pitch/math.tau
    outer = pitch_radius-row["pitch_line_differential_mm"]
    depth = row["groove_depth_mm"]
    root = outer-depth
    bore = float(bore)
    if not 0 <= bore/2 < root:
        raise ValueError("The bore must be zero for a blank or smaller than the groove-root diameter")
    chord = row["bottom_chord_mm"]
    crest_width = groove["crest_width_mm"]
    scale,start = row["curve_scale_mm"],row["flank_start_coordinate_mm"]
    width_scale = (crest_width-chord)/(2*(scale-start))
    left = profile_g_tooth(scale,start,depth,chord,row["crest_radius_mm"],width_scale)
    outline = circular_timing_edge(size,teeth,outer,depth,chord,left)
    script, flange_diameter, flange_thickness = timing_pulley_solids(
        outline,width,bore,flanges,flange_dimensions,math.nextafter(2*outer,math.inf))
    result.update(
        teeth=teeth, pitch_mm=pitch, pitch_diameter_mm=2*pitch_radius, outside_diameter_mm=2*outer,
        groove_root_diameter_mm=2*root, groove_depth_mm=depth, groove_crest_width_mm=crest_width,
        groove_crest_radius_mm=row["crest_radius_mm"], groove_bottom_chord_mm=chord, flank_width_scale=width_scale,
        listed_outside_diameter_mm=row["listed_outside_diameters_mm"].get(str(teeth)),
        nominal_width_mm=float(width_key), minimum_face_width_mm=minimum_width, face_width_mm=width, bore_mm=bore,
        guide_flange_count=flanges, guide_flange_diameter_mm=flange_diameter, guide_flange_thickness_mm=flange_thickness,
        pulley_tables_url=dimensions["pulley_tables_url"], datum="Pulley axis along Z, toothed face centred on Z = 0 mm",
        representation="Nominal profile G synchronous pulley with flanks fitted to the tabulated crest width and bottom chord",
    )
    return script, result


def profile_h_half_tooth(points, root_radius, tip_radius):
    sign = 1 if points[-1][1] > points[0][1] else -1
    points = [(x,sign*(y-points[0][1])) for x,y in points]

    def arc(start, end, radius, side):
        x0,y0 = start
        x1,y1 = end
        dx,dy = x1-x0,y1-y0
        chord = math.hypot(dx,dy)
        if not 0 < chord <= 2*radius:
            raise ValueError("The tooth arc radius must span its two reference points")
        offset = side*math.sqrt(radius**2-(chord/2)**2)/chord
        cx,cy = (x0+x1)/2-dy*offset, (y0+y1)/2+dx*offset
        a = math.atan2(y0-cy,x0-cx)
        b = math.atan2(y1-cy,x1-cx)
        turn = math.remainder(b-a,math.tau)
        return [start, *((cx+radius*math.cos(th),cy+radius*math.sin(th))
                       for th in (a+turn*j/12 for j in range(1,12))), end]

    return arc(points[0],points[1],root_radius,1) + arc(points[2],points[3],tip_radius,-1)


def profile_h_belt(dimensions, size, teeth, width):
    row, result = sourced_row(dimensions, PROFILE_H_BELT_STANDARD, size)
    if not isinstance(teeth,int) or teeth < 3:
        raise ValueError("A circular belt requires a whole number of at least three teeth")
    width = positive_mm(width, "Belt width")
    width_key = f"{width:g}"
    if width_key not in row["width_tolerances_mm"]:
        raise ValueError(f"{size} permits nominal widths of {', '.join(row['width_tolerances_mm'])} mm")
    pitch = row["pitch_mm"]
    length = teeth*pitch
    pitch_radius = length/math.tau
    root = pitch_radius-row["pitch_line_differential_mm"]
    radius = row["root_radius_mm"],row["tip_radius_mm"]
    inner_tooth = profile_h_half_tooth(row["inner_half_tooth_points_mm"],*radius)
    inner_depth = inner_tooth[-1][1]
    bore = circular_timing_edge(size,teeth,root,inner_depth,0,inner_tooth)
    height = row["whole_height_mm"]
    outer = root+height-inner_depth
    outer_points = row["outer_half_tooth_points_mm"]
    outer_depth = 0
    if outer_points:
        outer_tooth = profile_h_half_tooth(outer_points,*radius)
        outer_depth = outer_tooth[-1][1]
        if height <= inner_depth+outer_depth:
            raise ValueError(f"{size} must have positive backing thickness")
        outline = circular_timing_edge(size,teeth,outer-outer_depth,outer_depth,0,outer_tooth,direction=1)
    else:
        segments = max(128,8*teeth)
        phis = (math.tau*i/segments for i in range(segments))
        outline = [(outer*math.cos(a),outer*math.sin(a)) for a in phis]
    width_band = 0 if length <= 840 else 1 if length <= 1680 else 2
    result.update(
        teeth=teeth, pitch_mm=pitch, nominal_pitch_length_mm=length, pitch_diameter_mm=2*pitch_radius,
        inner_root_diameter_mm=2*root, inside_diameter_mm=2*(root-inner_depth), outside_diameter_mm=2*outer,
        whole_height_mm=height, inner_tooth_height_mm=inner_depth, outer_tooth_height_mm=outer_depth,
        backing_thickness_mm=height-inner_depth-outer_depth, root_radius_mm=radius[0], tip_radius_mm=radius[1],
        double_sided=bool(outer_points), width_mm=width, width_tolerance_mm=row["width_tolerances_mm"][width_key][width_band],
        pitch_line_differential_mm=row["pitch_line_differential_mm"], width_table_source_url=dimensions["width_table_source_url"],
        datum="Circular belt axis along Z, width centred on Z = 0 mm, double-sided teeth aligned",
        representation="Endless profile H synchronous belt with circular root and tip arcs",
    )
    return f'units("mm")\ncomponent = extrude2d({outline}, {-width/2}, {width/2}, holes={[bore]})\n', result


def imperial_timing_belt(dimensions, size, teeth, width, layout="single"):
    row, result = sourced_row(dimensions, IMPERIAL_TIMING_BELT_STANDARD, size)
    if not isinstance(teeth, int) or teeth < 3:
        raise ValueError("A circular belt requires a whole number of at least three teeth")
    if layout not in ("single", "double-aligned", "double-staggered"):
        raise ValueError("Choose single, double-aligned or double-staggered teeth")
    width = positive_mm(width, "Belt width")
    width_key = f"{width:g}"
    if width_key not in row["widths"]:
        raise ValueError(f"{size} permits nominal widths of {', '.join(row['widths'])} mm")
    double = layout != "single"
    phase = .5 if layout == "double-staggered" else 0
    pitch = row["pitch_mm"]
    length = teeth*pitch
    pitch_radius = length/math.tau
    depth = row["tooth_height_mm"]
    height = row["double_height_mm"] if double else row["single_height_mm"]
    half_root = row["root_reference_width_mm"]/2
    angle = row["tooth_angle_deg"]
    half_tip = half_root - depth*math.tan(math.radians(angle/2))
    root_radius, tip_radius = row["root_radius_mm"], row["tip_radius_mm"]
    # The midpoint of the unrounded tip edge splits the symmetric profile in half.
    corners = [(-pitch/2,0), (-half_root,0), (-half_tip,depth), (0,depth), (half_tip,depth), (half_root,0), (pitch/2,0)]
    rounded = filleted_outline(corners, (0,root_radius,tip_radius,0,tip_radius,root_radius,0), steps=8)
    left = rounded[1:rounded.index((0,depth))]
    tip_chord = -2*left[-1][0]
    offset = row["pitch_line_differential_mm"]
    root = pitch_radius-offset
    bore = circular_timing_edge(size,teeth,root,depth,tip_chord,left)
    outer = root+height-depth
    if double:
        outline = circular_timing_edge(size,teeth,outer-depth,depth,tip_chord,left,direction=1,phase=phase)
    else:
        segments = max(128,8*teeth)
        angles = (math.tau*i/segments for i in range(segments))
        outline = [(outer*math.cos(a),outer*math.sin(a)) for a in angles]
    width_data = row["widths"][width_key]
    width_band = bisect_left(dimensions["widths_length_boundaries_mm"],round(length,9))
    tolerance = row["listed_length_tolerances_mm"].get(str(teeth))
    length_deviation = None
    if tolerance is not None:
        length_deviation = [-2*tolerance,1.5*tolerance] if double else [-tolerance,tolerance]
    result.update(
        layout=layout, outside_tooth_phase_pitches=phase if double else None, teeth=teeth,
        pitch_mm=pitch, nominal_pitch_length_mm=length, pitch_diameter_mm=2*pitch_radius,
        listed_pitch_length=tolerance is not None, length_deviation_mm=length_deviation,
        nominal_width_mm=width, width_designation=width_data["code"], width_tolerance_mm=width_data["tolerance_mm"][width_band],
        inner_root_diameter_mm=2*root, inside_diameter_mm=2*(root-depth), outside_diameter_mm=2*outer,
        whole_height_mm=height, tooth_height_mm=depth, backing_thickness_mm=height-(2 if double else 1)*depth,
        tooth_angle_deg=angle, root_reference_width_mm=2*half_root, tip_chord_mm=tip_chord,
        root_radius_mm=root_radius, tip_radius_mm=tip_radius, pitch_line_differential_mm=offset,
        pitch_datum_source_url=dimensions["pitch_datum_source_url"],
        datum="Circular belt axis along Z, width centred on Z = 0 mm",
        representation="Endless trapezoidal synchronous belt with tangent root and tip transitions in the nominal section",
    )
    return f'units("mm")\ncomponent = extrude2d({outline}, {-width/2}, {width/2}, holes={[bore]})\n', result


def repeat_radial_groove(left, outer, floor, teeth):
    left = [(math.atan2(x,y),math.hypot(x,y)) for x,y in left]
    half_sector = math.pi/teeth
    if any(not -half_sector < a < 0 for a,_ in left):
        raise ValueError("The groove profile must leave a crest land between adjacent grooves")
    land_angles = [-half_sector+(left[0][0]+half_sector)*i/4 for i in range(4)]
    sector = ([(a,outer) for a in land_angles] + left + [(0,floor)]
              + [(-a,r) for a,r in reversed(left)] + [(-a,outer) for a in reversed(land_angles[1:])])
    return [(r*math.cos(i*2*half_sector+a),r*math.sin(i*2*half_sector+a)) for i in range(teeth) for a,r in sector]


def straight_timing_pulley_profile(outer, floor, floor_width, beta, crest_radius, floor_radius, teeth):
    sine, cosine = math.sin(beta),math.cos(beta)
    floor_x = -floor_width/2
    # Intersect the flank offset with the concentric crest fillet centre locus.
    centre_radius = outer-crest_radius
    normal_coordinate = floor_x*cosine + floor*sine
    centre_normal = normal_coordinate-crest_radius
    if centre_radius <= abs(centre_normal):
        raise ValueError("The crest radius cannot fit on the selected pulley")
    centre_tangent = math.sqrt(centre_radius**2-centre_normal**2)
    cx = cosine*centre_normal - sine*centre_tangent
    cy = sine*centre_normal + cosine*centre_tangent
    crest_start = math.atan2(cy,cx)

    floor_cx = floor_x+floor_radius*(1-sine)/cosine
    floor_cy = floor+floor_radius
    floor_end_tangent = (-sine*floor_cx+cosine*floor_cy)
    if floor_cx >= 0 or floor_end_tangent >= centre_tangent:
        raise ValueError("The floor and crest fillets must leave a straight flank and flat floor")
    left = [(cx+crest_radius*math.cos(a),cy+crest_radius*math.sin(a)) for a in
            (crest_start+(beta-crest_start)*i/8 for i in range(9))]
    if floor_radius:
        left.extend((floor_cx+floor_radius*math.cos(a),floor_cy+floor_radius*math.sin(a)) for a in
                    (math.pi+beta+(math.pi/2-beta)*i/8 for i in range(9)))
    else:
        left.append((floor_x,floor))
    return repeat_radial_groove(left,outer,floor,teeth)


def trim_rack_envelope_loop(first, second):
    # At small tooth counts the envelope branches can cross before their nominal join.
    for i,(a,b) in enumerate(zip(first,first[1:])):
        ux,uy = b[0]-a[0],b[1]-a[1]
        for j,(c,d) in enumerate(zip(second,second[1:])):
            vx,vy = d[0]-c[0],d[1]-c[1]
            determinant = ux*vy-uy*vx
            if abs(determinant) < 1e-18:
                continue
            dx,dy = c[0]-a[0],c[1]-a[1]
            t = (dx*vy-dy*vx)/determinant
            v = (dx*uy-dy*ux)/determinant
            if 0 < t < 1 and 0 < v < 1:
                return first[:i+1]+[(a[0]+t*ux,a[1]+t*uy)]+second[j+1:]
    return first+second[1:]


def rack_envelope_point(pitch_radius, x, radial, slope):
    # The rack's instantaneous motion is tangent to its profile at contact.
    tangent = radial*slope
    roll = (x-tangent)/pitch_radius
    base = pitch_radius+radial
    return tangent*math.cos(roll)+base*math.sin(roll),base*math.cos(roll)-tangent*math.sin(roll)


def involute_timing_pulley_profile(pitch_radius, offset, rack, teeth):
    beta = math.radians(rack["pressure_angle_deg"])
    height, half_tip = rack["tooth_height_mm"], rack["virtual_tip_width_mm"]/2
    tip_radius, root_radius = rack["tip_radius_mm"], rack["root_radius_mm"]
    taper = math.tan(beta)
    setback = math.tan(math.pi/4-beta/2)
    crest_cx = -half_tip-height*taper-root_radius*setback
    floor_cx = -half_tip+tip_radius*setback

    def envelope(x, depth, slope):
        return rack_envelope_point(pitch_radius,x,-offset-depth,slope)

    def arc(x, depth, radius, start, end):
        angles = [start+(end-start)*i/32 for i in range(33)]
        return [envelope(x+radius*math.cos(a),depth+radius*math.sin(a),-math.cos(a)/math.sin(a)) for a in angles]

    crest = arc(crest_cx,root_radius,root_radius,-math.pi/2,-beta)
    crest_start = crest_cx+root_radius*math.cos(beta),root_radius*(1-math.sin(beta))
    floor_start = floor_cx-tip_radius*math.cos(beta),height-tip_radius*(1-math.sin(beta))
    flank = [envelope(crest_start[0]+(floor_start[0]-crest_start[0])*i/32,
                      crest_start[1]+(floor_start[1]-crest_start[1])*i/32,1/taper) for i in range(33)]
    floor_arc = arc(floor_cx,height-tip_radius,tip_radius,math.pi-beta,math.pi/2)
    left = trim_rack_envelope_loop(crest,flank)+floor_arc[1:]
    outer = pitch_radius-offset
    return repeat_radial_groove(left,outer,outer-height,teeth)


def imperial_timing_pulley(dimensions, size, teeth, nominal_width, bore, face_width=None, flanges=0,
                           flange_dimensions=None, floor_radius=None, groove_style="straight"):
    row, result = sourced_row(dimensions, IMPERIAL_TIMING_PULLEY_STANDARD, size)
    if not isinstance(teeth,int) or teeth < row["minimum_teeth"]:
        raise ValueError(f"{size} requires at least {row['minimum_teeth']} whole grooves")
    if flanges not in (0,1,2) or bool(flanges) != (flange_dimensions is not None):
        raise ValueError("Choose zero, one or two guide flanges. Supply a diameter and thickness when using flanges")
    width_key = f"{positive_mm(nominal_width,'Nominal pulley width'):g}"
    if width_key not in row["minimum_face_widths_mm"]:
        raise ValueError(f"{size} permits nominal widths of {', '.join(row['minimum_face_widths_mm'])} mm")
    minimum_width = row["minimum_face_widths_mm"][width_key][0 if flanges else 1]
    width = minimum_width if face_width is None else positive_mm(face_width,"Pulley face width")
    if width < minimum_width:
        raise ValueError(f"{size} requires a face width of at least {minimum_width:g} mm")
    pitch = row["pitch_mm"]
    pitch_radius = teeth*pitch/math.tau
    outer = pitch_radius-row["pitch_line_differential_mm"]
    if groove_style not in ("straight","involute"):
        raise ValueError("Choose straight or involute grooves")
    rack = None
    if groove_style == "involute":
        if floor_radius is not None:
            raise ValueError("Involute grooves use the specified rack radii")
        rack = next(entry for entry in row["involute_racks"] if teeth >= entry["minimum_teeth"]
                    and (entry["maximum_teeth"] is None or teeth <= entry["maximum_teeth"]))
    depth = rack["tooth_height_mm"] if rack else row["groove_depth_mm"]
    floor = outer-depth
    bore = float(bore)
    if not 0 <= bore/2 < floor:
        raise ValueError("The bore must be zero for a blank or smaller than the groove-root diameter")
    if rack:
        outline = involute_timing_pulley_profile(pitch_radius,row["pitch_line_differential_mm"],rack,teeth)
        groove = dict(groove_style=groove_style,reference_rack=rack,reference_rack_url=dimensions["rack_source_url"])
        representation = "Nominal synchronous pulley with rack-generated involute grooves and optional flat guide flanges"
        result.update(source="ISO 19347:2015 Table 9, cross-checked against ISO 5294:2012 Table 1",
                      source_url=dimensions["rack_source_url"])
    else:
        max_floor_radius = row["groove_floor_radius_maximum_mm"]
        floor_radius = max_floor_radius if floor_radius is None else float(floor_radius)
        if not 0 <= floor_radius <= max_floor_radius:
            raise ValueError(f"The groove floor radius must be between 0 and {max_floor_radius:g} mm")
        beta = row["flank_half_angle_deg"]
        floor_width, crest_radius = row["groove_virtual_floor_width_mm"],row["crest_radius_mm"]
        outline = straight_timing_pulley_profile(outer,floor,floor_width,math.radians(beta),crest_radius,floor_radius,teeth)
        groove = dict(groove_virtual_floor_width_mm=floor_width,flank_half_angle_deg=beta,
                      groove_floor_radius_mm=floor_radius,groove_crest_radius_mm=crest_radius)
        representation = "Nominal synchronous pulley with straight-sided grooves and optional flat guide flanges"
    minimum_guide_diameter = 2*(outer+row["minimum_guide_height_mm"])
    script, flange_diameter, flange_thickness = timing_pulley_solids(
        outline,width,bore,flanges,flange_dimensions,minimum_guide_diameter)
    result.update(
        teeth=teeth, pitch_mm=pitch, pitch_diameter_mm=2*pitch_radius, outside_diameter_mm=2*outer,
        pitch_line_differential_mm=row["pitch_line_differential_mm"], groove_root_diameter_mm=2*floor,
        groove_depth_mm=depth,
        nominal_width_mm=float(width_key), minimum_face_width_mm=minimum_width, face_width_mm=width, bore_mm=bore,
        minimum_guide_diameter_mm=minimum_guide_diameter, guide_flange_count=flanges,
        guide_flange_diameter_mm=flange_diameter, guide_flange_thickness_mm=flange_thickness,
        width_source_url=dimensions["width_source_url"], datum="Pulley axis along Z, toothed face centred on Z = 0 mm",
        representation=representation, **groove,
    )
    return script, result


def iso54_module(dimensions, module):
    module = positive_mm(module,"Normal module")
    series = next((name for name,modules in dimensions["modules_mm"].items() if module in modules),None)
    if series is None:
        raise ValueError(f"{module:g} mm is not an ISO 54 normal module")
    return module,series


def spur_gear(dimensions, size, module, teeth, width, bore=0, shift=0, thinning=0):
    row, result = sourced_row(dimensions, SPUR_GEAR_STANDARD, size)
    module,series = iso54_module(dimensions,module)
    if not isinstance(teeth,int) or teeth < 3:
        raise ValueError("A spur gear requires at least three whole teeth")
    width = positive_mm(width,"Gear face width")
    alpha = math.radians(row["pressure_angle_deg"])
    taper = math.tan(alpha)
    pitch_radius = module*teeth/2
    circular_pitch = math.pi*module
    base_radius = pitch_radius*math.cos(alpha)
    addendum = (row["addendum_coefficient"]+shift)*module
    dedendum = (row["dedendum_coefficient"]-shift)*module
    tool_tip_radius = row["tool_tip_radius_coefficient"]*module
    fillet_setback = tool_tip_radius*(1-math.sin(alpha))
    if not addendum > 0 or not fillet_setback < dedendum < pitch_radius:
        raise ValueError("The gear must leave an addendum, a reference-circle flank and a positive root radius")
    nominal_thickness = circular_pitch/2+2*shift*module*taper
    thickness = nominal_thickness-thinning
    if not 0 <= thinning or not 0 < thickness < circular_pitch:
        raise ValueError("Tooth thinning must leave positive reference tooth thickness and tooth space")
    root, outer = pitch_radius-dedendum,pitch_radius+addendum
    bore = float(bore)
    if not 0 <= bore/2 < root:
        raise ValueError("The bore must be zero for an unbored gear or smaller than the root diameter")

    def rack_flank_x(radial):
        return -(circular_pitch-thickness)/2-radial*taper

    # Intersect the rack-generated involute with the cylindrical tip surface.
    cotangent = 1/taper
    crest_delta = outer**2-pitch_radius**2
    upper = crest_delta/(pitch_radius+math.sqrt(pitch_radius**2+(1+cotangent**2)*crest_delta))
    lower = -dedendum+fillet_setback
    flank_heights = [upper*i/32 for i in range(32,-1,-1)]+[lower*i/32 for i in range(1,33)]
    flank = [rack_envelope_point(pitch_radius,rack_flank_x(v),v,cotangent) for v in flank_heights]
    tip_centre = rack_flank_x(-dedendum)+fillet_setback/math.cos(alpha)
    if tip_centre >= 0:
        raise ValueError("The selected tool radius must leave a gap between the root transitions")
    angles = (math.pi-alpha+(alpha-math.pi/2)*i/32 for i in range(33))
    fillet = [rack_envelope_point(pitch_radius,tip_centre+tool_tip_radius*math.cos(a),
                                  -dedendum+tool_tip_radius*(1-math.sin(a)),-math.cos(a)/math.sin(a))
              for a in angles]
    left = trim_rack_envelope_loop(flank,fillet)
    outline = repeat_radial_groove(left,outer,root,teeth)
    bore_angles = (math.tau*i/128 for i in range(128))
    holes = [[(bore/2*math.cos(a),bore/2*math.sin(a)) for a in bore_angles]] if bore else []
    result.update(
        rack_type=size, module_mm=module, module_series=series,
        module_discouraged=module in dimensions["discouraged_modules_mm"], teeth=teeth,
        pressure_angle_deg=row["pressure_angle_deg"], profile_shift_coefficient=shift, tooth_thinning_mm=thinning,
        reference_tooth_thickness_mm=thickness, circular_pitch_mm=circular_pitch, base_pitch_mm=circular_pitch*math.cos(alpha),
        reference_diameter_mm=2*pitch_radius, base_diameter_mm=2*base_radius, tip_diameter_mm=2*outer,
        root_diameter_mm=2*root, addendum_mm=addendum, dedendum_mm=dedendum,
        basic_rack_clearance_mm=module*row["root_clearance_coefficient"], generated_tool_tip_radius_mm=tool_tip_radius,
        root_transition_trimmed=len(left)<len(flank)+len(fillet)-1, tip_tooth_thickness_mm=2*outer*(math.pi/teeth+math.atan2(*left[0])),
        face_width_mm=width, bore_mm=bore, modules_source_url=dimensions["modules_source_url"],
        geometry_standard_url=dimensions["geometry_standard_url"],
        datum="Gear axis along Z, face centred on Z = 0 mm and a tooth space centred on +X",
        representation="External spur gear with involute flanks and a root envelope generated from a rounded reference rack",
    )
    return f'units("mm")\ncomponent = extrude2d({outline}, {-width/2}, {width/2}, holes={holes})\n', result


def straight_gear_rack(dimensions, size, module, width, backing, length=None, teeth=None, phase=0, thinning=0):
    row, result = sourced_row(dimensions, STRAIGHT_GEAR_RACK_STANDARD, size)
    module,series = iso54_module(dimensions,module)
    width = positive_mm(width,"Rack face width")
    backing = positive_mm(backing,"Backing thickness below the tooth root")
    pitch = math.pi*module
    if teeth is not None:
        if length is not None or not isinstance(teeth,int) or teeth < 1:
            raise ValueError("Specify a positive whole number of pitches or a rack cut length")
        length = pitch*teeth
    length = positive_mm(length,"Rack cut length")
    if not 0 <= phase < 1:
        raise ValueError("Tooth phase must be between zero and one pitch, excluding one")
    angle = row["pressure_angle_deg"]
    taper = math.tan(math.radians(angle))
    addendum = row["addendum_coefficient"]*module
    dedendum = row["dedendum_coefficient"]*module
    half_reference = pitch/4-thinning/2
    half_tip = half_reference-addendum*taper
    half_root = half_reference+dedendum*taper
    if not 0 <= thinning or not 0 < half_tip < half_root < pitch/2:
        raise ValueError("Tooth thinning must leave positive rack tip thickness")
    root_radius = row["rack_root_radius_coefficient"]*module
    section = [(-pitch/2,-dedendum),(-half_root,-dedendum),(-half_tip,addendum),
               (half_tip,addendum),(half_root,-dedendum),(pitch/2,-dedendum)]
    tooth = filleted_outline(section,(0,root_radius,0,0,root_radius,0),steps=12)[1:-1]
    top = timing_belt_cut_edge(tooth,pitch,length,phase)
    bottom = -dedendum-backing
    outline = [(0,bottom),(length,bottom),*reversed(top)]
    result.update(
        rack_type=size, module_mm=module, module_series=series,
        module_discouraged=module in dimensions["discouraged_modules_mm"],
        pressure_angle_deg=angle, cut_length_mm=length, face_width_mm=width, backing_thickness_mm=backing,
        pitch_mm=pitch, number_of_pitches=length/pitch, tooth_phase_pitches=phase, tooth_thinning_mm=thinning,
        reference_tooth_thickness_mm=2*half_reference, tip_tooth_thickness_mm=2*half_tip,
        addendum_mm=addendum, dedendum_mm=dedendum, root_radius_mm=root_radius,
        basic_rack_clearance_mm=module*row["root_clearance_coefficient"],
        overall_height_mm=addendum+dedendum+backing, left_cut_face_height_mm=top[0][1]-bottom,
        right_cut_face_height_mm=top[-1][1]-bottom, modules_source_url=dimensions["modules_source_url"],
        datum="Cut length along X, width centred on Y = 0 mm and pitch line at Z = 0 mm",
        representation="Straight gear rack cut with nominal sharp tips, tangent root fillets and a rectangular backing",
    )
    return f'units("mm")\ncomponent = extrude2d({outline}, {-width/2}, {width/2}) | rot(90, 0, 0)\n', result


def capsule_outline(start, end, radius):
    if start == end:
        angles = (math.tau*i/48 for i in range(48))
        return [(start[0]+radius*math.cos(a),start[1]+radius*math.sin(a)) for a in angles]
    direction = math.atan2(end[1]-start[1],end[0]-start[0])
    return [(cx+radius*math.cos(a),cy+radius*math.sin(a))
            for (cx,cy), offset in ((start,math.pi/2),(end,-math.pi/2))
            for a in (direction+offset+math.pi*i/24 for i in range(25))]


def segment_clearance(a, b, c, d):
    def point_distance(p, start, end):
        x,y = end[0]-start[0],end[1]-start[1]
        if x == y == 0:
            return math.dist(p,start)
        t = ((p[0]-start[0])*x+(p[1]-start[1])*y)/(x*x+y*y)
        t = min(1,max(0,t))
        return math.dist(p,(start[0]+t*x,start[1]+t*y))

    ux,uy = b[0]-a[0],b[1]-a[1]
    vx,vy = d[0]-c[0],d[1]-c[1]
    determinant = ux*vy-uy*vx
    if determinant:
        dx,dy = c[0]-a[0],c[1]-a[1]
        t = (dx*vy-dy*vx)/determinant
        s = (dx*uy-dy*ux)/determinant
        if 0 <= t <= 1 and 0 <= s <= 1:
            return 0
    return min(point_distance(a,c,d),point_distance(b,c,d),point_distance(c,a,b),point_distance(d,a,b))


def castor_plate_outline(dimensions, row, size, bolt, slot_span, corner_radius):
    bolts = row["fixing_bolt_diameters_mm"]
    bolt = bolts[0] if bolt is None else bolt
    if bolt not in bolts:
        raise ValueError(f"{size} permits fixing bolt diameters of {', '.join(map(str,bolts))} mm")
    clearance = dimensions["clearance_medium_mm"][f"{bolt:g}"]
    radius = clearance/2
    if not math.isfinite(slot_span) or slot_span < 0:
        raise ValueError("Slot span must be non-negative")
    if not math.isfinite(corner_radius) or corner_radius < 0:
        raise ValueError("Corner radius must be non-negative")
    min_span = row["slotted_minimum_span_mm"]
    if slot_span and min_span is not None and slot_span < min_span:
        raise ValueError(f"{size} requires at least {min_span:g} mm between slot end centres")
    x,y = (value/2 for value in row["outer_dimensions_mm"])
    sx,sy = (value/2 for value in row["bolt_pitch_mm"])
    if row["shape"] == "triangular":
        clip = 2*(x-sx)
        boundary = [(-x,-y),(x,-y),(x,clip-x),(clip-y,y),(-x,y)]
        axes = [((-sx,-sy),(-sx,-sy)),((sx,-sy),(sx-slot_span,-sy)),((-sx,sy),(-sx,sy-slot_span))]
    else:
        boundary = [(-x,-y),(x,-y),(x,y),(-x,y)]
        centres = [(-sx,-sy),(sx,-sy),(sx,sy),(-sx,sy)]
        spacing = math.hypot(sx,sy)
        if slot_span >= spacing:
            raise ValueError("A rectangular plate slot must stop short of the plate centre")
        axes = [((a,b),(a-a*slot_span/spacing,b-b*slot_span/spacing)) for a,b in centres]
    if any(segment_clearance(a,b,c,d) <= clearance for i,(a,b) in enumerate(axes) for c,d in axes[i+1:]):
        raise ValueError("The mounting holes or slots must leave material between them")
    if corner_radius:
        boundary = filleted_outline(boundary,[corner_radius]*len(boundary),steps=8)
    holes = [capsule_outline(a,b,radius) for a,b in axes]
    for (ax,ay),(bx,by) in zip(boundary,boundary[1:]+boundary[:1]):
        if any((bx-ax)*(py-ay)-(by-ay)*(px-ax) <= 0 for hole in holes for px,py in hole):
            raise ValueError("The mounting holes must clear the top plate boundary")
    return boundary,holes,axes,bolt,clearance


def castor_top_plate(dimensions, size, thickness, bolt=None, wheel=None, slot_span=0, corner_radius=0):
    standard = dimensions["standard"]
    if standard not in (CASTOR_PLATE_STANDARD,HIGHER_SPEED_CASTOR_PLATE_STANDARD):
        raise ValueError(f"Expected dimension data for {CASTOR_PLATE_STANDARD} or {HIGHER_SPEED_CASTOR_PLATE_STANDARD}")
    row, result = sourced_row(dimensions, standard, size)
    thickness = positive_mm(thickness,"Top plate thickness")
    wheels = row["compatible_wheel_diameters_mm"]
    if wheel is not None:
        wheel = positive_mm(wheel,"Wheel diameter")
        if wheels is not None and wheel not in wheels:
            raise ValueError(f"{size} permits wheel diameters of {', '.join(map(str,wheels))} mm")
    outline,holes,axes,bolt,clearance = castor_plate_outline(dimensions,row,size,bolt,slot_span,corner_radius)
    result.update(
        plate_class=size, plate_shape=row["shape"], nominal_outer_dimensions_mm=row["outer_dimensions_mm"],
        bolt_pitch_mm=row["bolt_pitch_mm"], bolt_diameter_mm=bolt, hole_width_mm=clearance, hole_count=len(axes),
        fixing_hole_axes_mm=axes, slot_centre_span_mm=slot_span, plate_thickness_mm=thickness,
        corner_radius_mm=corner_radius, wheel_diameter_mm=wheel, compatible_wheel_diameters_mm=wheels,
        hole_clearance_standard_url=dimensions["clearance_standard_url"],
        datum="Plate envelope centred in XY and bearing face at Z = 0 mm",
        representation="Castor top plate with nominal medium-clearance mounting holes or slots",
    )
    return f'units("mm")\ncomponent = extrude2d({outline}, {-thickness}, 0, holes={holes})\n', result


def castor_solid_stem(dimensions, size, nominal=None, actual=None, length=None, collar=None,
                      cross_hole="none", hole=None, hole_centre=None):
    row, result = sourced_row(dimensions, CASTOR_STEM_STANDARD, size)
    diameters = row["stem_diameters_mm"]
    nominal = diameters[0] if nominal is None else nominal
    if nominal not in diameters:
        raise ValueError(f"{size} permits nominal stem diameters of {', '.join(map(str,diameters))} mm")
    tolerance = dimensions["stem_diameter_negative_tolerance_mm"]
    actual = nominal if actual is None else positive_mm(actual,"Actual stem diameter")
    if not 0 <= round(nominal-actual,12) <= tolerance:
        raise ValueError(f"The stem diameter must be {nominal-tolerance:g} to {nominal:g} mm")
    minimum_length = dimensions["minimum_length_diameter_ratio"]*nominal
    length = minimum_length if length is None else positive_mm(length,"Stem length above the collar")
    if length < minimum_length:
        raise ValueError(f"The stem must extend at least {minimum_length:g} mm above the collar")
    collar_diameter, collar_thickness = collar or (2*nominal,nominal/4)
    collar_diameter = positive_mm(collar_diameter,"Collar diameter")
    collar_thickness = positive_mm(collar_thickness,"Collar thickness")
    if collar_diameter <= actual:
        raise ValueError("The collar diameter must exceed the stem diameter")
    r = actual/2
    c = collar_diameter/2
    section = [(0,-collar_thickness),(c,-collar_thickness),(c,0),(r,0),(r,length),(0,length)]
    shape = f"revolve({section}, segs=128)"
    thread = None
    if cross_hole not in ("none","plain","threaded"):
        raise ValueError("Choose no cross hole, a plain bore or a threaded cross hole")
    if hole is not None and cross_hole != "plain":
        raise ValueError("Set the cross-hole diameter only for the plain form")
    if cross_hole == "none" and hole_centre is not None:
        raise ValueError("Set a cross-hole position only for a stem with a cross hole")
    if cross_hole == "plain":
        low, high = dimensions["plain_cross_hole_range_mm"]
        hole = low if hole is None else positive_mm(hole,"Plain cross-hole diameter")
        if not low <= hole <= high:
            raise ValueError(f"The plain cross-hole diameter must be {low:g} to {high:g} mm")
    elif cross_hole == "threaded":
        thread = dimensions["threaded_cross_hole"]
        hole = thread["major_diameter_mm"]-5*math.sqrt(3)*thread["pitch_mm"]/8
    scripts = (f'units("mm")\ncomponent = {shape}\n',)
    if hole is not None:
        reference = dimensions["cross_hole_centre_mm"]
        position_tolerance = dimensions["cross_hole_centre_tolerance_mm"]
        hole_centre = reference if hole_centre is None else positive_mm(hole_centre,"Cross-hole centre above the collar")
        if abs(round(hole_centre-reference,12)) > position_tolerance or not hole/2 < hole_centre < length-hole/2:
            raise ValueError(f"The cross-hole centre must be within {position_tolerance:g} mm of {reference:g} mm above the collar")
        # Alternate circle sampling avoids slivers where the two tessellated cylinders cross.
        scripts = tuple(f'units("mm")\ncomponent = {shape} | cut('
                        f'cyl({hole/2},{actual+2},segs={segments},z0={-r-1}) | rot(0,90,0) | move(0,0,{hole_centre}))\n'
                        for segments in (64,60,68,72,56))
    result.update(
        wheel_diameter_mm=row["wheel_diameter_mm"], nominal_stem_diameter_mm=nominal, stem_diameter_mm=actual,
        stem_diameter_negative_tolerance_mm=tolerance, minimum_stem_length_mm=minimum_length, stem_length_mm=length,
        collar_diameter_mm=collar_diameter, collar_thickness_mm=collar_thickness,
        cross_hole_form=cross_hole, cross_hole_diameter_mm=hole, cross_hole_centre_mm=hole_centre,
        cross_hole_thread=thread, cross_hole_source_url=dimensions["cross_hole_source_url"],
        datum="Stem axis along Z, collar top at Z = 0 mm and cross-hole axis along X",
        representation=("Castor stem and collar with a smooth basic minor-diameter M8 cross hole" if thread
                        else "Castor stem and collar with a nominal plain cross hole" if hole else "Plain castor stem and collar"),
    )
    return scripts, result


def castor_wheel_sections(dimensions, size, hub_width=None, axle=None, diameter=None, actual_hub_width=None,
                          tread_width=None, tread_depth=None, hub_diameter=None, shoulder_radius=None):
    row, result = sourced_row(dimensions, CASTOR_WHEEL_STANDARD, size)
    nominal = row["nominal_diameter_mm"]
    hub_widths = row["hub_width_and_axle_mm"]
    hub_width = float(next(iter(hub_widths))) if hub_width is None else positive_mm(hub_width,"Nominal hub width")
    key = f"{hub_width:g}"
    if key not in hub_widths:
        raise ValueError(f"{size} permits nominal hub widths of {', '.join(hub_widths)} mm")
    bores = hub_widths[key]
    axle = bores[0] if axle is None else positive_mm(axle,"Nominal axle diameter")
    if axle not in bores:
        raise ValueError(f"{size} with a {hub_width:g} mm hub permits axle diameters of {', '.join(map(str,bores))} mm")
    diameter_tolerance = nominal*dimensions["wheel_diameter_tolerance_percent"]/100
    diameter = nominal if diameter is None else positive_mm(diameter,"Actual wheel diameter")
    if abs(round(diameter-nominal,12)) > diameter_tolerance:
        raise ValueError(f"{size} wheel diameter tolerance is ±{diameter_tolerance:g} mm")
    hub_tolerance = hub_width*dimensions["hub_width_negative_tolerance_percent"]/100
    width = hub_width if actual_hub_width is None else positive_mm(actual_hub_width,"Actual hub width")
    if not 0 <= round(hub_width-width,12) <= hub_tolerance:
        raise ValueError(f"The actual hub width must be {hub_width-hub_tolerance:g} to {hub_width:g} mm")

    radius = diameter/2
    tread_width = .8*width if tread_width is None else positive_mm(tread_width,"Tread width")
    tread_depth = .16*radius if tread_depth is None else positive_mm(tread_depth,"Radial tread depth")
    hub_diameter = max(1.7*axle,.28*diameter) if hub_diameter is None else positive_mm(hub_diameter,"Hub body diameter")
    hub_r,bore_r = hub_diameter/2,axle/2
    tread_inner = radius-tread_depth
    if not 0 < bore_r < hub_r < tread_inner:
        raise ValueError("The bore, hub and tread must leave positive core wall thickness")
    shoulder = min(tread_depth/4,tread_width/8) if shoulder_radius is None else float(shoulder_radius)
    if not 0 <= shoulder < min(tread_depth,tread_width/2):
        raise ValueError("The tread shoulder radius must leave a straight running surface and side face")
    half_tread,half_hub = tread_width/2,width/2
    if half_tread == half_hub:
        core = [(bore_r,-half_hub),(tread_inner,-half_tread),(tread_inner,half_tread),(bore_r,half_hub)]
    else:
        core = [(bore_r,-half_hub),(hub_r,-half_hub),(hub_r,-half_tread),(tread_inner,-half_tread),
                (tread_inner,half_tread),(hub_r,half_tread),(hub_r,half_hub),(bore_r,half_hub)]
    tread = [(tread_inner,-half_tread),(radius,-half_tread),(radius,half_tread),(tread_inner,half_tread)]
    if shoulder:
        tread = filleted_outline(tread,(0,shoulder,shoulder,0),steps=12)
    result.update(
        nominal_wheel_diameter_mm=nominal, wheel_diameter_mm=diameter, wheel_diameter_tolerance_mm=diameter_tolerance,
        nominal_hub_width_mm=hub_width, hub_width_mm=width, hub_width_negative_tolerance_mm=hub_tolerance,
        axle_diameter_mm=axle, bore_mm=axle, hub_body_diameter_mm=hub_diameter,
        tread_width_mm=tread_width, tread_depth_mm=tread_depth, tread_shoulder_radius_mm=shoulder,
        core_tread_interface_diameter_mm=2*tread_inner, overall_axial_width_mm=max(tread_width,width),
        datum="Wheel axis along Z, hub and tread centred on Z = 0 mm",
        representation="Industrial castor wheel with a stepped bored core and a separate rounded tread band",
    )
    return core+core[:1],tread+tread[:1],result


def industrial_castor_wheel(dimensions, size, hub_width=None, axle=None, diameter=None, actual_hub_width=None,
                            tread_width=None, tread_depth=None, hub_diameter=None, shoulder_radius=None):
    core,tread,result = castor_wheel_sections(dimensions,size,hub_width,axle,diameter,actual_hub_width,
                                              tread_width,tread_depth,hub_diameter,shoulder_radius)
    return f'units("mm")\nCore = revolve({core}, segs=128)\nTread = revolve({tread}, segs=128)\n', result


def convex_hull_2d(points):
    def boundary(ordered):
        chain = []
        for x,y in ordered:
            while len(chain) > 1:
                ax,ay = chain[-2]
                bx,by = chain[-1]
                if (bx-ax)*(y-ay)-(by-ay)*(x-ax) > 0:
                    break
                chain.pop()
            chain.append((x,y))
        return chain[:-1]

    ordered = sorted(set(points))
    return boundary(ordered)+boundary(reversed(ordered))


def castor_fork_mesh(offset, axle_z, axle_radius, boss, half_bridge_x, bridge_bottom, thickness):
    # Split the convex outline at bore-sector rays before tessellating the
    # cheek. The pre-triangulated faces stay valid after arbitrary swivel yaw.
    angles = [math.tau*i/128 for i in range(128)]
    circle = [(math.cos(a),math.sin(a)) for a in angles]
    bore = [(axle_radius*x,axle_radius*y) for x,y in circle]
    outline = convex_hull_2d([(boss*x,boss*y) for x,y in circle]+[
        (-half_bridge_x-offset,bridge_bottom-axle_z),(half_bridge_x-offset,bridge_bottom-axle_z),
    ])
    for x,y in outline:
        angle = math.atan2(y,x)%math.tau
        if all(abs(math.remainder(angle-a,math.tau))>1e-10 for a in angles):
            angles.append(angle)
    angles.sort()

    def ring(poly):
        edges = [(x,y,xx-x,yy-y) for (x,y),(xx,yy) in zip(poly,poly[1:]+poly[:1])]
        points = []
        for angle in angles:
            u,v = math.cos(angle),math.sin(angle)
            # The centre lies inside a convex ring, so its forward ray ends
            # at the nearest edge's supporting line.
            radius = min((x*dy-y*dx)/normal for x,y,dx,dy in edges
                         if (normal:=u*dy-v*dx)>0)
            points.append((offset+radius*u,axle_z+radius*v))
        return points

    outer,inner = ring(outline),ring(bore)
    count = len(angles)
    vertices = [(x,y,z) for z in (0,thickness) for loop in (outer,inner) for x,y in loop]
    obj = [f"v {x:.15g} {y:.15g} {z:.15g}\n" for x,y,z in vertices]
    for i in range(1,count+1):
        j = i%count+1
        oi,oj,ii,ij = i,j,i+count,j+count
        ti,tj,ui,uj = oi+2*count,oj+2*count,ii+2*count,ij+2*count
        for a,b,c,d in ((oi,ii,ij,oj),(ti,tj,uj,ui),(oi,oj,tj,ti),(ii,ui,uj,ij)):
            for triangle in ((a,b,c),(a,c,d)):
                # Put the short edge first so a slender triangle's normal is
                # computed from a short and a long vector after placement.
                index = min(range(3),key=lambda k:math.dist(vertices[triangle[k]-1],vertices[triangle[(k+1)%3]-1]))
                u,v,w = triangle[index:]+triangle[:index]
                obj.append(f"f {u} {v} {w}\n")
    return "".join(obj)



def industrial_castor(dimensions, wheels, size, wheel_size, *, mode="swivel", bolt=None, hub_width=None, axle=None,
                      plate_thickness=8, fork_thickness=6, clearance=2, slot_span=0, corner_radius=0,
                      mount_height=None, offset=None, swivel_height=None, yaw=0):
    row, result = sourced_row(dimensions,HIGHER_SPEED_CASTOR_PLATE_STANDARD,size)
    if mode not in ("fixed","swivel"):
        raise ValueError("Choose a fixed or swivel castor")
    if not math.isfinite(yaw):
        raise ValueError("The swivel angle must be finite")
    yaw %= 360
    plate_thickness = positive_mm(plate_thickness,"Top plate thickness")
    fork_thickness = positive_mm(fork_thickness,"Fork thickness")
    clearance = positive_mm(clearance,"Running clearance")
    plate,holes,hole_axes,bolt,hole_width = castor_plate_outline(dimensions,row,size,bolt,slot_span,corner_radius)
    core,tread,wheel = castor_wheel_sections(wheels,wheel_size,hub_width,axle)
    wheel_radius = wheel["wheel_diameter_mm"]/2
    axle_radius = wheel["axle_diameter_mm"]/2
    if mode == "fixed":
        if (offset is not None and offset != 0) or swivel_height is not None or yaw:
            raise ValueError("A fixed castor uses zero offset and swivel angle and no pivot")
        offset, swivel_height = 0,0
    else:
        lower,upper = wheels["sizes"][wheel_size]["swivel_offset_mm"]
        offset = (lower+upper)/2 if offset is None else positive_mm(offset,"Swivel offset")
        if not lower <= offset <= upper:
            raise ValueError(f"{wheel_size} mm wheels permit swivel offsets of {lower:g} to {upper:g} mm")
        swivel_height = fork_thickness if swivel_height is None else positive_mm(swivel_height,"Swivel envelope height")
    minimum_height = 2*wheel_radius+plate_thickness+swivel_height+fork_thickness+clearance
    height = minimum_height if mount_height is None else positive_mm(mount_height,"Overall castor height")
    if height < minimum_height:
        raise ValueError(f"The castor needs at least {minimum_height:g} mm of overall height")

    bridge_top = -plate_thickness-swivel_height
    bridge_bottom = bridge_top-fork_thickness
    axle_z = wheel_radius-height
    half_inside = wheel["overall_axial_width_mm"]/2+clearance
    half_fork = half_inside+fork_thickness
    boss = max(.1*2*wheel_radius,axle_radius+1.25*fork_thickness)
    half_bridge_x = min(1.3*boss,min(abs(x) for h in holes for x,_ in h)-clearance)
    if boss >= wheel_radius or half_bridge_x <= 0 or axle_z+boss >= bridge_bottom:
        raise ValueError("The fork must leave a bridge, axle boss and clearance from the mounting holes")
    heading = f" | rot(0,0,{yaw})" if yaw else ""
    wheel_transform = f" | rot(90,0,0) | move({offset},0,{axle_z}){heading}"
    mounting = [
        'units("mm")',
        f"Mounting_plate = extrude2d({plate}, {-plate_thickness}, 0, holes={holes})",
        f"Bridge = box({2*half_bridge_x},{2*half_fork},{fork_thickness},z0={bridge_bottom}){heading}",
    ]
    running_gear = [
        f"Wheel_core = revolve({core}, segs=128){wheel_transform}",
        f"Tread = revolve({tread}, segs=128){wheel_transform}",
        f"Axle = cyl({axle_radius},{2*half_fork},segs=128,z0={-half_fork}){wheel_transform}",
    ]
    swivel_outer = None
    if mode == "swivel":
        swivel_outer = min(half_bridge_x,half_fork,min(math.hypot(x,y) for h in holes for x,y in h)-clearance)
        if swivel_outer <= 0:
            raise ValueError("The swivel envelope must leave clearance to the mounting holes")
        running_gear.append(f"Pivot = cyl({swivel_outer},{swivel_height},segs=128,z0={bridge_top})")
    cheek = castor_fork_mesh(offset,axle_z,axle_radius,boss,half_bridge_x,bridge_bottom,fork_thickness)
    forks = [
        f'Fork_left = load("profile.obj") | move(0,0,{half_inside}) | rot(90,0,0){heading}',
        f'Fork_right = load("profile.obj") | move(0,0,{-half_fork}) | rot(90,0,0){heading}',
    ]
    script = '\n'.join([*mounting,*forks,*running_gear])+'\n'
    centre_x,centre_y = offset*math.cos(math.radians(yaw)),offset*math.sin(math.radians(yaw))
    result.update(
        plate_class=size, castor_mode=mode, bolt_diameter_mm=bolt, mounting_clearance_hole_width_mm=hole_width,
        bolt_pitch_mm=row["bolt_pitch_mm"], mounting_hole_axes_mm=hole_axes, plate_thickness_mm=plate_thickness,
        slot_centre_span_mm=slot_span, fork_thickness_mm=fork_thickness,
        axle_boss_diameter_mm=2*boss, bridge_length_mm=2*half_bridge_x, running_clearance_mm=clearance,
        fork_inner_width_mm=2*half_inside, axle_length_mm=2*half_fork, wheel=wheel, axle_centre_mm=[centre_x,centre_y,axle_z],
        overall_height_mm=height, minimum_overall_height_mm=minimum_height, swivel_offset_mm=offset,
        swivel_angle_deg=yaw, swivel_envelope_height_mm=swivel_height,
        swivel_envelope_diameter_mm=2*swivel_outer if swivel_outer else None,
        swivel_offset_source_url=wheels["swivel_offset_source_url"],
        datum="Mounting face at Z = 0 mm, wheel contact at negative Z and swivel axis at X = Y = 0 mm",
        representation="Industrial castor with a standard mounting and wheel interface, a fork, axle and optional swivel envelope",
    )
    return script,cheek,result


def circular_bolted_plate(bore, outside, bolt_circle, hole, hole_count, thickness):
    def contour(radius, segments, cx=0, cy=0):
        return [(cx + radius * math.cos(angle), cy + radius * math.sin(angle))
                for angle in (math.tau * i / segments for i in range(segments))]

    first_hole = math.pi / hole_count
    centres = [(bolt_circle * math.cos(angle), bolt_circle * math.sin(angle))
               for angle in (first_hole + math.tau * i / hole_count for i in range(hole_count))]
    holes = [contour(bore / 2, 128)] if bore else []
    extrusion_holes = 32 - len(holes)
    holes.extend(contour(hole, 48, x, y) for x, y in centres[:extrusion_holes])
    shape = f"extrude2d({contour(outside, 128)}, 0, {thickness}, holes={holes})"
    if extra_centres := centres[extrusion_holes:]:
        # Sculta limits an extruded outline to 32 holes, including the bore.
        tools = [f"cyl({hole}, {thickness + 2}, segs=48, z0=-1) | move({x},{y},0)" for x, y in extra_centres]
        cutter = tools[0] + "".join(f" | union({tool})" for tool in tools[1:])
        shape += f" | cut({cutter})"
    return shape, first_hole


def pipe_flange(dimensions, size, facing=None, bore=None, hole_count=None, *, standard=PLATE_FLANGE_STANDARD):
    row, result = sourced_row(dimensions, standard, size)
    blind = standard == BLIND_FLANGE_STANDARD
    if facing is None:
        facing = "A" if float(row["pn"]) <= 40 else "B1"
    if facing not in ("A", "B1", "B2"):
        raise ValueError("Choose facing A, B1 or B2")
    dn = row["dn"]
    if blind:
        if bore is not None:
            raise ValueError("A blind flange has a closed centre")
        bore = 0
    else:
        bore_tolerance = .5 if dn <= 100 else 1 if dn <= 400 else 1.5 if dn <= 600 else 3
        table_bore = row["bore_mm"]
        if table_bore is None and bore is None:
            raise ValueError(f"{size} requires a purchaser-specified --bore-mm")
        bore = positive_mm(table_bore if bore is None else bore, "Bore diameter")
        if table_bore is not None and not table_bore <= bore <= table_bore + bore_tolerance:
            raise ValueError(f"{size} requires a bore between {table_bore:g} and {table_bore + bore_tolerance:g} mm")
        if bore <= row["mating_pipe_od_mm"]:
            raise ValueError("The bore must clear the mating pipe outside diameter")
        result.update(bore_mm=bore, bore_tolerance_mm=[0, bore_tolerance],
                      purchaser_specified_bore=table_bore is None, mating_pipe_od_mm=row["mating_pipe_od_mm"])
    hole_count = row["bolt_holes"] if hole_count is None else hole_count
    if hole_count not in (row["bolt_holes"], *row["alternate_bolt_holes"]):
        raise ValueError(f"{size} does not have a {hole_count}-hole pattern")
    outside = positive_mm(row["outer_diameter_mm"], "Outside diameter") / 2
    bolt_circle = positive_mm(row["bolt_circle_mm"], "Bolt circle diameter") / 2
    hole = positive_mm(row["bolt_hole_mm"], "Bolt hole diameter") / 2
    total_thickness = positive_mm(row["thickness_mm"], "Thickness")
    height = 0 if facing == "A" else positive_mm(row["raised_face_height_mm"], "Raised face height")
    face = None if facing == "A" else positive_mm(row["raised_face_diameter_mm"], "Raised face diameter") / 2
    thickness = total_thickness - height
    if not bore / 2 < bolt_circle - hole < bolt_circle + hole < outside or thickness <= 0:
        raise ValueError("The bore and bolt holes must fit within the plate ring")
    if face is not None and not bore / 2 < face < bolt_circle - hole:
        raise ValueError("The raised face must clear the bore and the bolt holes")

    shape, first_hole = circular_bolted_plate(bore, outside, bolt_circle, hole, hole_count, thickness)
    chamfer = 0
    if face is not None:
        chamfer = min(height / 2, (bolt_circle - hole - face) / 2)
        raised = [(bore / 2, thickness - .25), (face + chamfer, thickness - .25),
                  (face + chamfer, thickness), (face, thickness + chamfer),
                  (face, total_thickness), (bore / 2, total_thickness)]
        if bore:
            raised.append(raised[0])
        shape += f" | union(revolve({raised}, segs=128))"
    flange_type = "05" if blind else "01"
    representation = (
        "Type 05 steel blind flange with cylindrical bolt holes and nominal jointing face"
        if blind else "Type 01 steel plate flange with cylindrical bolt holes and nominal jointing face"
    )
    result.update(
        flange_type=flange_type, dn=dn, pn=row["pn"], dimensions_pn=row["dimensions_pn"], facing=facing,
        outside_diameter_mm=2 * outside, thickness_mm=total_thickness, plate_land_thickness_mm=thickness,
        bolt_circle_mm=2 * bolt_circle, bolt_hole_mm=2 * hole,
        bolt_holes=hole_count, bolt=row["bolt"], first_hole_angle_deg=math.degrees(first_hole),
        raised_face_diameter_mm=None if face is None else 2 * face, raised_face_height_mm=height,
        raised_face_chamfer_mm=chamfer, facing_surface_ra_um=[.8, 3.2] if facing == "B2" else [3.2, 12.5],
        datum="Flange axis along Z, back face at Z = 0 mm",
        representation=representation,
    )
    return f'units("mm")\ncomponent = {shape}\n', result


def axial_drill_pattern_mesh(hole, circle, count, lower, upper):
    sides = 48
    contour = [(hole*math.cos(math.tau*j/sides), hole*math.sin(math.tau*j/sides)) for j in range(sides)]
    vertices = []
    faces = []
    for i in range(count):
        angle = math.pi/count + math.tau*i/count
        x, y = circle*math.cos(angle), circle*math.sin(angle)
        vertices.extend(f"v {x+dx:.15g} {y+dy:.15g} {z:.15g}\n"
                        for z in (lower, upper) for dx,dy in contour)
        base = 1 + i*2*sides
        faces.append("f " + " ".join(str(base+j) for j in reversed(range(sides))) + "\n")
        for j in range(sides):
            k = (j+1)%sides
            faces.append(f"f {base+j} {base+k} {base+k+sides} {base+j+sides}\n")
        faces.append("f " + " ".join(str(base+sides+j) for j in range(sides)) + "\n")
    return "".join(vertices + faces)


def asme_b16_5_jointing_face(row, size, facing, inner, bolt_clearance):
    ring = None
    face_outline = []
    face = height = 0
    if facing == "RF":
        face = row["raised_face_diameter_mm"] / 2
        height = row["raised_face_height_mm"]
        if not inner < face < bolt_clearance:
            raise ValueError(f"{size} raised face must clear the bore and the bolt holes")
        face_outline = [(inner, -height), (face, -height)]
    elif facing == "RTJ":
        ring = row.get("ring_joint")
        if ring is None:
            raise ValueError(f"{size} has no ring-joint facing in Table 5")
        height, face = ring["groove_depth_mm"], ring["outer_diameter_mm"] / 2
        pitch, half_width = ring["pitch_diameter_mm"] / 2, ring["groove_width_mm"] / 2
        opening_left, opening_right = pitch-half_width, pitch+half_width
        offset = height * math.tan(math.radians(ring["half_angle_deg"]))
        if not inner < opening_left < opening_right < min(face,bolt_clearance) or offset >= half_width:
            raise ValueError(f"{size} ring-joint groove must clear the bore, face edge and bolt holes")
        face_outline = [(inner, -height), (opening_left, -height), (opening_left+offset, 0),
                        (opening_right-offset, 0), (opening_right, -height), (face, -height)]
        radius = ring["bottom_radius_mm"]
        face_outline = filleted_outline(face_outline, (0, 0, radius, radius, 0, 0))
    return face_outline, face, height, ring


def welding_neck_flange(dimensions, size, bore=None, weld_end="prepared", facing="RF"):
    row, result = sourced_row(dimensions, WELDING_NECK_FLANGE_STANDARD, size)
    if bore is None:
        bore = row["bore_mm"]
    if bore is None:
        raise ValueError(f"{size} requires the mating pipe inside diameter as --bore-mm")
    bore = positive_mm(bore, "Bore diameter")
    inner = bore / 2
    pipe = row["weld_end_diameter_mm"] / 2
    hub = row["hub_diameter_mm"] / 2
    outside = row["outside_diameter_mm"] / 2
    circle = row["bolt_circle_mm"] / 2
    hole = row["bolt_hole_diameter_mm"] / 2
    tf = row["minimum_plate_thickness_mm"]
    length = row["length_through_hub_mm"]
    wall = round(pipe - inner, 12)
    if not 0 < inner < pipe <= hub < circle - hole < circle + hole < outside:
        raise ValueError(f"{size} bore, hub and drilling dimensions must leave positive wall and clearance")
    face_outline, face, height, ring = asme_b16_5_jointing_face(row,size,facing,inner,circle-hole)
    if weld_end == "square":
        end_outline, angles, root = [(0, pipe)], [], wall
    else:
        end_outline, angles, root = weld_end_profile(inner, pipe, wall, bevel_land=2 if wall >= 5 else 1.6)

    bevel_depth = end_outline[-1][0]
    neck = length - tf
    end_turn = min(neck/3 - bevel_depth, 6.4) if not angles else 6.4
    collar_start = length - bevel_depth - end_turn
    if collar_start - tf + 1e-10 < 2*neck/3:
        raise ValueError("The specified bore leaves insufficient hub height for the prepared weld end")
    profile = [(hub, tf)]
    if hub > pipe:
        profile.append((pipe, collar_start))
    profile.extend((radius, length - offset) for offset, radius in reversed(end_outline))
    profile.append((inner, length))
    if len(angles) == 2:
        fillets = [0] * len(profile)
        fillets[-3] = 3
        profile = filleted_outline(profile, fillets)
    count = row["bolt_hole_count"]
    mesh = None
    scripts = []
    if face > circle-hole:
        # Drill the continuous section where the raised land intersects the bolt pattern.
        # Imported polygonal cutters avoid stale analytic-surface IDs after the cut.
        first = math.pi/count
        outline = face_outline + [(face, 0), (outside, 0), (outside, tf)] + profile + face_outline[:1]
        mesh = axial_drill_pattern_mesh(hole, circle, count, -height-1, tf+1)
        scripts.append(f'units("mm")\ncomponent = revolve({outline}, segs=128) | cut(load("profile.obj"))\n')
    else:
        shape, first = circular_bolted_plate(bore, outside, circle, hole, count, tf)
        # Vary internal overlap to avoid sliver triangles at coincident tessellated surfaces.
        for overlap in (.25, .125, .375, .5, .75, 1.0):
            joint = tf - overlap
            hub_profile = [(inner, joint), (hub, joint), *profile, (inner, joint)]
            script = f'units("mm")\ncomponent = {shape} | union(revolve({hub_profile}, segs=128))'
            if face_outline:
                face_profile = face_outline + [(face, overlap), (inner, overlap), face_outline[0]]
                script += f" | union(revolve({face_profile}, segs=128))"
            scripts.append(script+"\n")
    facing_label = {"RF": "Raised-face", "FF": "Flat-face", "RTJ": "Ring-joint"}[facing]
    result.update(
        nps=row["nps"], pressure_class=row["pressure_class"], dimensions_class=row["dimensions_class"],
        outside_diameter_mm=2 * outside, minimum_plate_thickness_mm=tf, length_through_hub_mm=length,
        overall_length_mm=length + height, bore_mm=bore, tabulated_bore_mm=row["bore_mm"],
        hub_diameter_mm=2 * hub, tapered_hub_height_mm=collar_start - tf,
        weld_end_diameter_mm=2 * pipe, nominal_pipe_wall_mm=wall, weld_end=weld_end,
        weld_end_root_face_mm=root, weld_end_bevel_angles_deg=angles, weld_end_bevel_depth_mm=bevel_depth,
        weld_end_bevel_blend_radius_mm=3 if len(angles) == 2 else None,
        weld_end_straight_turn_mm=end_turn, raised_face_diameter_mm=2 * face, raised_face_height_mm=height,
        facing=facing, ring_joint=ring,
        bolt_circle_mm=2 * circle, bolt_hole_diameter_mm=2 * hole, bolt_hole_count=row["bolt_hole_count"],
        bolt_diameter_in=row["bolt_diameter_in"], first_hole_angle_deg=math.degrees(first),
        drilling_source_url=row["drilling_source_url"],
        facing_source_url=dimensions["facing_source_url"] if ring is None else ring["source_url"],
        welding_end_source_url=dimensions["welding_end_source_url"],
        datum="Flange axis along Z, plain flange face at Z = 0 mm and weld end at positive Z",
        representation=f"{facing_label} welding neck flange "
                       "with a straight bore and nominal smooth jointing face",
    )
    return tuple(scripts), mesh, result


def asme_b16_5_bored_flange(dimensions, row, size, bore, taper, facing, counterbore=None, corner_radius=None):
    if not 0 <= taper <= 7:
        raise ValueError("Flange hub taper must be between 0 and 7 degrees")
    if facing not in ("RF","FF","RTJ"):
        raise ValueError("Choose raised face, flat face, or ring joint")
    inner, hub = bore/2,row["hub_diameter_mm"]/2
    tf, length = row["minimum_plate_thickness_mm"],row["length_through_hub_mm"]
    hub_end = hub-(length-tf)*math.tan(math.radians(taper))
    circle, hole = row["bolt_circle_mm"]/2,row["bolt_hole_diameter_mm"]/2
    outside = row["outside_diameter_mm"]/2
    if counterbore is None:
        opening = inner
        inside_outline = [(inner,length)]
    else:
        diameter, depth = counterbore
        opening, shoulder = diameter/2,length-depth
        if not inner < opening or not 0 < shoulder < length:
            raise ValueError(f"{size} socket must leave a shoulder above the jointing face")
        inside_outline = [(opening,length),(opening,shoulder),(inner,shoulder)]
    if not 0 < opening < hub_end <= hub < circle-hole < circle+hole < outside or not length > tf > 0:
        raise ValueError(f"{size} bore, hub and drilling dimensions must leave positive wall and clearance")
    face_profile, face, height, ring = asme_b16_5_jointing_face(row,size,facing,inner,circle-hole)
    face_opening = inner
    if corner_radius is not None:
        face_opening = inner+corner_radius
        if not 0 < corner_radius < length or not face_opening < circle-hole:
            raise ValueError(f"{size} bore corner radius must clear the hub end and the bolt holes")
        angles = (math.pi+math.pi*i/32 for i in range(16))
        inside_outline.extend((face_opening+corner_radius*math.cos(a),corner_radius*(1+math.sin(a))) for a in angles)
    outline = face_profile + ([(face,0)] if face else [(face_opening,0)])
    outline += [(outside,0),(outside,tf),(hub,tf),(hub_end,length),*inside_outline,outline[0]]
    count = row["bolt_hole_count"]
    cutter = axial_drill_pattern_mesh(hole,circle,count,-height-1,tf+1)
    script = f'units("mm")\ncomponent = revolve({outline}, segs=128) | cut(load("profile.obj"))\n'
    result = dict(
        nps=row["nps"], pressure_class=row["pressure_class"], dimensions_class=row["dimensions_class"],
        outside_diameter_mm=2*outside, plate_thickness_mm=tf, length_through_hub_mm=length, overall_length_mm=length+height,
        bore_mm=bore, nominal_pipe_outside_diameter_mm=row["nominal_pipe_outside_diameter_mm"],
        hub_diameter_mm=2*hub, hub_end_diameter_mm=2*hub_end, hub_taper_deg=taper,
        bolt_circle_mm=2*circle, bolt_hole_diameter_mm=2*hole, bolt_hole_count=count,
        bolt_diameter_in=row["bolt_diameter_in"], first_hole_angle_deg=180/count,
        facing=facing, jointing_face_diameter_mm=2*face, jointing_face_height_mm=height, ring_joint=ring,
        drilling_source_url=row["drilling_source_url"],
        facing_source_url=dimensions["facing_source_url"] if ring is None else ring["source_url"],
        datum="Flange axis along Z, plain flange face at Z = 0 mm and hub at positive Z",
    )
    return script,cutter,result


def slip_on_flange(dimensions, size, bore=None, taper=0, facing="RF"):
    row, source = sourced_row(dimensions, SLIP_ON_FLANGE_STANDARD, size)
    minimum_bore = row["minimum_slip_on_bore_mm"]
    tolerance = row["slip_on_bore_positive_tolerance_mm"]
    bore = minimum_bore if bore is None else positive_mm(bore,"Slip-on bore")
    if not 0 <= round(bore-minimum_bore,12) <= tolerance:
        raise ValueError(f"{size} slip-on bore must be between {minimum_bore:g} and {minimum_bore+tolerance:g} mm")
    script,cutter,result = asme_b16_5_bored_flange(dimensions,row,size,bore,taper,facing)
    return script,cutter,{
        **source, **result, "minimum_slip_on_bore_mm": minimum_bore, "slip_on_bore_positive_tolerance_mm": tolerance,
        "representation": "Slip-on welding flange with a straight through bore and nominal smooth jointing face",
    }


def socket_welding_flange(dimensions, size, bore=None, socket=None, taper=0, facing="RF"):
    row, source = sourced_row(dimensions, SOCKET_WELD_FLANGE_STANDARD, size)
    nominal_bore, nominal_socket = row["through_bore_mm"],row["socket_diameter_mm"]
    bore = nominal_bore if bore is None else bore
    if bore is None:
        raise ValueError(f"{size} requires the mating pipe inside diameter as --bore-mm")
    bore = positive_mm(bore,"Through bore")
    bore_tolerance = row["through_bore_tolerance_mm"]
    if bore_tolerance is not None and abs(round(bore-nominal_bore,12)) > bore_tolerance:
        raise ValueError(f"{size} through bore must be within {bore_tolerance:g} mm of {nominal_bore:g} mm")
    socket = nominal_socket if socket is None else positive_mm(socket,"Socket diameter")
    socket_tolerance = row["socket_diameter_tolerance_mm"]
    if abs(round(socket-nominal_socket,12)) > socket_tolerance:
        raise ValueError(f"{size} socket diameter must be within {socket_tolerance:g} mm of {nominal_socket:g} mm")
    if not bore < row["nominal_pipe_outside_diameter_mm"] < socket:
        raise ValueError(f"{size} through bore and socket must fit the mating pipe wall and outside diameter")
    depth = row["socket_depth_mm"]
    script,cutter,result = asme_b16_5_bored_flange(dimensions,row,size,bore,taper,facing,(socket,depth))
    return script,cutter,{
        **source, **result, "socket_diameter_mm": socket, "nominal_socket_diameter_mm": nominal_socket,
        "socket_diameter_tolerance_mm": socket_tolerance, "socket_depth_mm": depth, "tabulated_through_bore_mm": nominal_bore,
        "through_bore_tolerance_mm": bore_tolerance,
        "representation": "Socket-welding flange with a cylindrical pipe socket, shoulder and nominal smooth jointing face",
    }


def lapped_joint_flange(dimensions, size, bore=None, taper=0):
    row, source = sourced_row(dimensions, LAPPED_JOINT_FLANGE_STANDARD, size)
    minimum_bore = row["minimum_lapped_bore_mm"]
    tolerance = row["lapped_bore_positive_tolerance_mm"]
    bore = minimum_bore if bore is None else positive_mm(bore,"Lapped flange bore")
    if not 0 <= round(bore-minimum_bore,12) <= tolerance:
        raise ValueError(f"{size} lapped flange bore must be between {minimum_bore:g} and {minimum_bore+tolerance:g} mm")
    radius = positive_mm(row["bore_corner_radius_mm"],"Bore corner radius")
    script,cutter,result = asme_b16_5_bored_flange(dimensions,row,size,bore,taper,"FF",corner_radius=radius)
    return script,cutter,{
        **source, **result, "minimum_lapped_bore_mm": minimum_bore, "lapped_bore_positive_tolerance_mm": tolerance,
        "bore_corner_radius_mm": radius, "face_opening_diameter_mm": bore+2*radius,
        "representation": "Lapped joint flange with a flat bearing face and rounded stub-end clearance",
    }


def ring_joint_gasket(dimensions, size, section="octagonal"):
    row, result = sourced_row(dimensions, TYPE_R_GASKET_STANDARD, size)
    if section not in ("octagonal", "oval"):
        raise ValueError("Choose an octagonal or oval Type R section")
    height = row[f"{section}_height_mm"]
    if height is None:
        raise ValueError(f"{size} has no {section} section in Table RJ-5-1")
    pitch = row["pitch_diameter_mm"]/2
    half_width = row["radial_width_mm"]/2
    half_height = height/2
    inner, outer = pitch-half_width, pitch+half_width
    if not 0 < inner < outer:
        raise ValueError("The gasket section must have a positive width and bore")
    details = {}
    if section == "octagonal":
        flat = row["octagonal_flat_width_mm"]
        corner_radius = row["corner_radius_mm"]
        bevel = dimensions["bevel_half_angle_deg"]
        rise = (half_width-flat/2)/math.tan(math.radians(bevel))
        if not 0 < rise < half_height:
            raise ValueError("The bevel must leave a straight side between the ends")
        outer_side = half_height-rise
        left, right = pitch-flat/2, pitch+flat/2
        profile = [(left,-half_height), (right,-half_height), (outer,-outer_side), (outer,outer_side),
                   (right,half_height), (left,half_height), (inner,outer_side), (inner,-outer_side)]
        profile = filleted_outline(profile, (corner_radius,corner_radius,0,0,corner_radius,corner_radius,0,0))
        details.update(bevel_half_angle_deg=bevel, nominal_flat_width_mm=flat, corner_radius_mm=corner_radius)
    else:
        half_straight = half_height-half_width
        if half_straight <= 0:
            raise ValueError("The oval section must have room for both semicircular ends")
        steps = 48
        profile = [(pitch+half_width*math.cos(angle), centre+half_width*math.sin(angle))
                   for start,centre in ((0,half_straight),(math.pi,-half_straight))
                   for angle in (start+math.pi*i/steps for i in range(steps+1))]
        details.update(selected_end_radius_mm=half_width)
    result.update(
        section=section, pitch_diameter_mm=2*pitch, radial_width_mm=2*half_width, height_mm=height,
        inside_diameter_mm=2*inner, outside_diameter_mm=2*outer,
        b16_5_welding_neck_designations=row["b16_5_welding_neck_designations"],
        datum="Ring axis along Z, section centred on Z = 0 mm",
        representation=f"Type R metal ring-joint gasket with an {section} section",
        **details,
    )
    return f'units("mm")\ncomponent = revolve({profile + profile[:1]}, segs=128)\n', result


def pressure_ring_joint_gasket(dimensions, size, section="octagonal", radius_fraction=None):
    standard = dimensions["standard"]
    row, result = sourced_row(dimensions, standard, size)
    type_bx = standard == TYPE_BX_GASKET_STANDARD
    type_name = "BX" if type_bx else "RX"
    if section != "octagonal":
        raise ValueError(f"{size} uses the octagonal Type {type_name} section")
    outer = row["outside_diameter_mm"]/2
    width = row["radial_width_mm"]
    inner = outer-width
    height = row["height_mm"]
    half_height = height/2
    flat = row["flat_width_mm"]
    bevel = dimensions["bevel_half_angle_deg"]
    slope = math.tan(math.radians(bevel))
    if type_bx:
        radius_fraction = .10 if radius_fraction is None else radius_fraction
        if not .08 <= radius_fraction <= .12:
            raise ValueError("Type BX corner radius must be 8% to 12% of the gasket height")
        radius = height*radius_fraction
        outer_flat = row["outside_flat_diameter_mm"]/2
        outer_rise = (outer-outer_flat)/slope
        result.update(nominal_size_mm=row["nominal_size_mm"], outside_flat_diameter_mm=2*outer_flat,
                      corner_radius_fraction=radius_fraction)
    else:
        if radius_fraction is not None:
            raise ValueError("Type RX uses the tabulated corner radius")
        radius = row["corner_radius_mm"]
        outer_rise = row["outer_bevel_height_mm"]
        outer_flat = outer-outer_rise*slope
    inner_flat = outer_flat-flat
    inner_rise = (inner_flat-inner)/slope
    if not 0 < inner < inner_flat < outer_flat < outer or not 0 < max(inner_rise,outer_rise) < half_height:
        raise ValueError(f"{size} bevels must leave a straight side between the ends")
    inner_side, outer_side = half_height-inner_rise, half_height-outer_rise
    profile = [(inner_flat,-half_height), (outer_flat,-half_height), (outer,-outer_side), (outer,outer_side),
               (outer_flat,half_height), (inner_flat,half_height), (inner,inner_side), (inner,-inner_side)]
    profile = filleted_outline(profile, (radius,radius,0,0,radius,radius,0,0))
    shape = f"revolve({profile + profile[:1]}, segs=128)"
    passage = row["pressure_passage_diameter_mm"]
    passage_radius = None
    mesh = None
    if passage is not None:
        passage_radius = (outer_flat+inner_flat)/2
        if passage/2 >= flat/2-radius*math.tan(math.radians((90-bevel)/2)):
            raise ValueError(f"{size} passage must fit between the rounded edges of the face flat")
        mesh = axial_drill_pattern_mesh(passage/2, passage_radius, 1, -half_height-1, half_height+1)
        shape += ' | cut(load("profile.obj"))'
    result.update(
        section=section, outside_diameter_mm=2*outer, inside_diameter_mm=2*inner, radial_width_mm=width,
        height_mm=height, nominal_flat_width_mm=flat, outer_bevel_height_mm=outer_rise,
        inner_bevel_height_mm=inner_rise, bevel_half_angle_deg=bevel, corner_radius_mm=radius,
        pressure_passage_diameter_mm=passage, passage_centre_radius_mm=passage_radius,
        datum="Ring axis along Z, section centred on Z = 0 mm, axial passage on negative X where specified",
        representation=("Type BX metal ring-joint gasket with an octagonal section"
                        if type_bx else "Type RX metal ring-joint gasket with an asymmetric octagonal section"),
    )
    return f'units("mm")\ncomponent = {shape}\n', mesh, result


def spiral_wound_gasket(dimensions, size, filler="graphite", inner_ring=None,
                        winding_thickness=None, ring_thickness=None):
    if dimensions["standard"] not in SPIRAL_WOUND_GASKET_STANDARDS:
        raise ValueError("Choose an ASME B16.20 spiral-wound gasket dimension recipe")
    row, result = sourced_row(dimensions, dimensions["standard"], size)
    if filler not in ("graphite", "ptfe"):
        raise ValueError("Choose graphite or ptfe filler")
    if inner_ring not in (None, "include", "omit"):
        raise ValueError("Choose whether to include or omit the inner ring")
    inner_required = filler == "ptfe" or row["inner_ring_required_by_class"]
    if inner_ring == "omit" and inner_required:
        raise ValueError(f"{size} requires an inner ring with {filler} filler")
    has_inner = inner_ring != "omit"
    nominal_winding = dimensions["winding_nominal_thickness_mm"]
    winding_tolerance = dimensions["winding_tolerance_mm"]
    winding = nominal_winding if winding_thickness is None else positive_mm(winding_thickness, "Winding thickness")
    low, high = (round(nominal_winding-winding_tolerance,10), round(nominal_winding+winding_tolerance,10))
    if not low <= winding <= high:
        raise ValueError(f"Winding thickness must be {low:g} to {high:g} mm")
    rings = dimensions["ring_nominal_thickness_mm"] if ring_thickness is None else positive_mm(ring_thickness, "Ring thickness")
    low, high = dimensions["ring_thickness_range_mm"]
    if not low <= rings <= high:
        raise ValueError(f"Ring thickness must be {low:g} to {high:g} mm")

    r_inner, r_outer, r_center, r_bore = (row[name]/2 for name in
        ("winding_inside_diameter_mm", "winding_outside_diameter_mm",
         "centering_ring_outside_diameter_mm", "inner_ring_inside_diameter_mm"))
    bead, span, clearance = .75, .75, .03
    winding_half, ring_half = winding/2, rings/2
    inside_land = r_inner+bead if has_inner else r_inner
    outside_land = r_outer-bead
    if not 0 < r_bore < r_inner < inside_land+clearance < outside_land < r_outer < r_center-clearance:
        raise ValueError(f"{size} ring diameters must leave room for the retaining profiles")
    seal = [(inside_land,-winding_half), (outside_land,-winding_half), (outside_land,-span),
            (r_outer,0), (outside_land,span), (outside_land,winding_half), (inside_land,winding_half)]
    if has_inner:
        seal.extend([(inside_land,span), (r_inner,0), (inside_land,-span)])
    center_land = outside_land+clearance
    centering = [(center_land,-ring_half), (r_center,-ring_half), (r_center,ring_half), (center_land,ring_half),
                 (center_land,span), (r_outer+clearance,0), (center_land,-span)]
    sections = {"Winding_envelope": seal, "Centering_ring": centering}
    if has_inner:
        inner_land = inside_land-clearance
        sections["Inner_ring"] = [(r_bore,-ring_half), (inner_land,-ring_half), (inner_land,-span),
                                  (r_inner-clearance,0), (inner_land,span), (inner_land,ring_half), (r_bore,ring_half)]
    lines = [f"{name} = revolve({section + section[:1]}, segs=128)" for name, section in sections.items()]
    result.update(
        nps=row["nps"], pressure_class=row["pressure_class"], dimensions_class=row["dimensions_class"],
        filler=filler, inner_ring_required=inner_required, has_inner_ring=has_inner,
        winding_inside_diameter_mm=2*r_inner, winding_outside_diameter_mm=2*r_outer,
        centering_ring_outside_diameter_mm=2*r_center, inner_ring_inside_diameter_mm=2*r_bore if has_inner else None,
        winding_thickness_mm=winding, ring_thickness_mm=rings, retaining_bead_radial_depth_mm=bead,
        retaining_bead_height_mm=2*span, selected_radial_clearance_mm=clearance,
        inner_ring_source_url=row["inner_ring_source_url"], section_source_url=dimensions["section_source_url"],
        rules_source_url=dimensions["rules_source_url"], datum="Gasket axis along Z, assembly centred on Z = 0 mm",
        representation="Spiral-wound gasket winding envelope and centering ring, with inner ring when specified",
    )
    if "flange_series" in row:
        result["flange_series"] = row["flange_series"]
    return 'units("mm")\n' + '\n'.join(lines) + '\n', result


def grooved_metal_gasket(dimensions, size, covering="graphite", *, core_thickness=None,
                         covering_thickness=None, centering_thickness=None, pitch=None, depth=None):
    if dimensions["standard"] not in GROOVED_METAL_GASKET_STANDARDS:
        raise ValueError("Choose an ASME B16.20 grooved metal gasket dimension recipe")
    row, result = sourced_row(dimensions, dimensions["standard"], size)
    if covering not in dimensions["covering_materials"]:
        raise ValueError(f"{size} covering must be a material from Table GM-3.1-1")
    settings = {}
    for label, value in (("Core thickness", core_thickness), ("Covering thickness", covering_thickness),
                         ("Groove pitch", pitch), ("Groove depth", depth)):
        key = label.lower().replace(" ", "_") + "_mm"
        minimum, nominal, maximum = dimensions[key]
        value = nominal if value is None else positive_mm(value, label)
        if not minimum <= value <= maximum:
            raise ValueError(f"{label} must be {minimum:g} to {maximum:g} mm")
        settings[key] = value
    half_core = settings["core_thickness_mm"]/2
    covering_height = settings["covering_thickness_mm"]
    pitch = settings["groove_pitch_mm"]
    depth = settings["groove_depth_mm"]
    centering = dimensions["centering_thickness_mm"] if centering_thickness is None else positive_mm(
        centering_thickness, "Centering ring thickness")
    if centering > 2*half_core:
        raise ValueError("Centering ring thickness must not exceed the core thickness")

    r_inner, r_outer, r_center = (row[key]/2 for key in
        ("core_inside_diameter_mm", "core_outside_diameter_mm", "centering_outside_diameter_mm"))
    radius = dimensions["groove_bottom_radius_mm"]
    half_mouth = depth + radius*(math.sqrt(2)-1)
    if not 0 < r_inner < r_outer < r_center or not 2*half_mouth < pitch:
        raise ValueError(f"{size} groove depth and pitch must leave a positive land")
    minimum_edge = .15
    count = 1 + math.floor((r_outer-r_inner-2*half_mouth-2*minimum_edge)/pitch)
    if count < 1:
        raise ValueError(f"{size} core is too narrow for the retaining lands and a groove")
    first = (r_inner+r_outer-(count-1)*pitch)/2
    top = [(r_inner,half_core)]
    for i in range(count):
        x = first+i*pitch
        top.append((x-half_mouth,half_core))
        angles = (math.radians(-135+j*90/4) for j in range(5))
        top.extend((x+radius*math.cos(angle),half_core-depth+radius*(1+math.sin(angle))) for angle in angles)
        top.append((x+half_mouth,half_core))
    top.append((r_outer,half_core))
    bridge = [(r_center,-centering/2), (r_center,centering/2)]
    if centering < 2*half_core:
        bridge = [(r_outer,-centering/2), *bridge, (r_outer,centering/2)]
    core = [(r,-z) for r,z in top] + bridge + top[::-1]
    cover_top = top + [(r_outer,half_core+covering_height),(r_inner,half_core+covering_height)]
    cover_bottom = [(r,-z) for r,z in reversed(cover_top)]
    profiles = {"Core_and_centering_ring": core, "Covering_upper": cover_top, "Covering_lower": cover_bottom}
    segments = 128 if r_center > 600 else 96
    lines = [f"{name} = revolve({profile + profile[:1]}, segs={segments})" for name, profile in profiles.items()]
    result.update(
        nps=row["nps"], pressure_class=row["pressure_class"], dimensions_class=row["dimensions_class"],
        core_inside_diameter_mm=2*r_inner, core_outside_diameter_mm=2*r_outer,
        centering_outside_diameter_mm=2*r_center, centering_thickness_mm=centering,
        covering_material=dimensions["covering_materials"][covering], groove_angle_deg=90,
        groove_bottom_radius_mm=radius, grooves_per_face=count, first_groove_radius_mm=first,
        circumferential_segments=segments,
        outer_and_inner_edge_land_mm=first-half_mouth-r_inner,
        section_source_url=dimensions["section_source_url"], materials_source_url=dimensions["materials_source_url"],
        datum="Gasket axis along Z, metal core centred on Z = 0 mm",
        representation="Concentrically grooved metal core with an integral centering ring and two conforming covers",
        **settings,
    )
    if "flange_series" in row:
        result["flange_series"] = row["flange_series"]
    return 'units("mm")\n' + '\n'.join(lines) + '\n', result


def flat_gasket(dimensions, size, thickness, material=None):
    standard = dimensions["standard"]
    row, result = sourced_row(dimensions, standard, size)
    thickness = positive_mm(thickness, "Gasket thickness")
    inside = positive_mm(row["inside_diameter_mm"], "Inside diameter")
    outside = positive_mm(row["outside_diameter_mm"], "Outside diameter")
    if inside >= outside:
        raise ValueError("The gasket outside diameter must exceed its inside diameter")
    if material is not None:
        if material not in dimensions.get("materials", {}):
            raise ValueError(f"Unknown gasket material code: {material}")
        sheet = dimensions["materials"][material]
        result.update(
            material=sheet["name"], material_code=material, material_source_url=sheet["source_url"],
            standard_sheet_thickness=thickness in sheet["standard_sheet_thicknesses_mm"],
        )
    inner, outer = inside / 2, outside / 2
    result.update(
        dn=row["dn"], pn=row["pn"], inside_diameter_mm=inside, outside_diameter_mm=outside,
        thickness_mm=thickness, datum="Gasket axis along Z, lower face at Z = 0 mm",
    )
    if standard == FULL_FACE_GASKET_SERIES:
        bolt_circle = positive_mm(row["bolt_circle_mm"], "Bolt circle diameter") / 2
        hole = positive_mm(row["bolt_hole_mm"], "Bolt hole diameter") / 2
        hole_count = row["bolt_holes"]
        if not inner < bolt_circle - hole < bolt_circle + hole < outer:
            raise ValueError("The bore and bolt holes must fit within the gasket ring")
        shape, first_hole = circular_bolted_plate(inside, outer, bolt_circle, hole, hole_count, thickness)
        result.update(
            gasket_type="FF", dimensions_pn=row["dimensions_pn"],
            bolt_circle_mm=2 * bolt_circle, bolt_hole_mm=2 * hole, bolt_holes=hole_count,
            first_hole_angle_deg=math.degrees(first_hole),
            representation="Flat full-face gasket with cylindrical bolt holes at the selected free thickness",
        )
    else:
        profile = [(inner, 0), (outer, 0), (outer, thickness), (inner, thickness), (inner, 0)]
        shape = f"revolve({profile}, segs=128)"
        if standard == FLAT_GASKET_SERIES:
            result.update(
                gasket_type="IBC", cast_iron_flange_only=row["cast_iron_flange_only"],
                representation="Flat inside-bolt-circle gasket at the selected free thickness",
            )
        else:
            joint = {
                TONGUE_GROOVE_GASKET_SERIES: "tongue-and-groove",
                SPIGOT_RECESS_GASKET_SERIES: "spigot-and-recess",
            }[standard]
            result.update(
                gasket_type=dimensions["gasket_type"], compatible_flange_facings=dimensions["compatible_flange_facings"],
                representation=f"Annular flat gasket for {joint} flanges at the selected free thickness",
            )
    return f'units("mm")\ncomponent = {shape}\n', result


def elbow_mesh(center_to_end, bend_radius, angle, inner, outer, end_profile):
    # Each station carries an outer ring and the corresponding constant-bore ring.
    stations = [(-center_to_end + depth, 0, 0, radius) for depth, radius in end_profile[:-1]]
    segments = round(64 * angle / (math.pi / 2))
    for i in range(segments + 1):
        direction = angle * i / segments
        x = -bend_radius * math.tan(angle / 2) + bend_radius * math.sin(direction)
        y = bend_radius * (1 - math.cos(direction))
        stations.append((x, y, direction, outer))
    stations.extend(((center_to_end - depth) * math.cos(angle), (center_to_end - depth) * math.sin(angle),
                     angle, radius) for depth, radius in reversed(end_profile[:-1]))
    return annular_sweep_mesh(stations, inner)


def annular_sweep_mesh(stations, inner):
    sides = 96
    ring = [(math.cos(math.tau * j / sides), math.sin(math.tau * j / sides)) for j in range(sides)]
    vertices = []
    for x, y, direction, radius in stations:
        nx, ny = math.sin(direction), -math.cos(direction)
        for r in (radius, inner):
            vertices.extend(f"v {x + r * c * nx:.12g} {y + r * c * ny:.12g} {r * s:.12g}\n" for c, s in ring)
    return "".join(vertices + annular_ring_faces(len(stations), sides))


def annular_ring_faces(station_count, sides):
    faces = []
    stride = 2 * sides
    last = (station_count - 1) * stride
    for j in range(sides):
        k = (j + 1) % sides
        faces.append(f"f {j+1} {k+1} {sides+k+1} {sides+j+1}\n")
        for start in range(0, last, stride):
            outer_j, outer_k = start + j + 1, start + k + 1
            faces.append(f"f {outer_j} {outer_j+stride} {outer_k+stride} {outer_k}\n")
            inner_j, inner_k = outer_j + sides, outer_k + sides
            faces.append(f"f {inner_j} {inner_k} {inner_k+stride} {inner_j+stride}\n")
        faces.append(f"f {last+j+1} {last+sides+j+1} {last+sides+k+1} {last+k+1}\n")
    return faces


def weld_end_profile(inner, outer, wall, *, bevel_land=1.6):
    root_face = bevel_land if wall > 3 else wall
    end_profile = [(0, inner + root_face)]
    bevel_angles = []
    if wall > 3:
        transition = 19 if wall > 22 else wall
        depth = (transition - root_face) * math.tan(math.radians(37.5))
        end_profile.append((depth, inner + transition))
        bevel_angles.append(37.5)
        if wall > 22:
            depth += (wall - transition) * math.tan(math.radians(10))
            end_profile.append((depth, outer))
            bevel_angles.append(10)
    return end_profile, bevel_angles, root_face


def butt_weld_elbow(dimensions, size, angle, wall):
    standard = dimensions["standard"]
    row, result = sourced_row(dimensions, standard, size)
    centers = row["center_to_end_mm"]
    if str(angle) not in centers:
        raise ValueError(f"{standard} NPS {size} supports {' or '.join(centers)} degrees")
    center_to_end = positive_mm(centers[str(angle)], "Center-to-end")
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter at bevel") / 2
    wall = positive_mm(wall, "Nominal wall thickness")
    inner = outer - wall
    if not 0 < inner < outer:
        raise ValueError("The nominal wall thickness must leave an open bore")
    end_profile, bevel_angles, root_face = weld_end_profile(inner, outer, wall)
    direction = math.radians(angle)
    end_depth = end_profile[-1][0]
    bend_radius = (center_to_end - end_depth) / math.tan(direction / 2)
    if bend_radius <= outer:
        raise ValueError("The weld ends and pipe diameter must fit the tabulated center-to-end distance")
    mesh = elbow_mesh(center_to_end, bend_radius, direction, inner, outer, end_profile)
    result.update(
        nps=size, angle_deg=angle, center_to_end_mm=center_to_end, outside_diameter_at_bevel_mm=2 * outer,
        bore_mm=2 * inner, wall_thickness_mm=wall, bend_centerline_radius_mm=bend_radius,
        weld_end_standard=dimensions["weld_end_standard"], weld_end_standard_url=dimensions["weld_end_standard_url"],
        weld_end_angles_deg=bevel_angles, root_face_mm=root_face, weld_end_depth_mm=end_depth,
        datum="Pipe tangents intersect at the origin. Inlet axis along +X and bend in the XY plane toward +Y",
        representation="Round constant-bore elbow with nominal weld ends for a joint without backing rings",
    )
    return mesh, result


def butt_weld_return(dimensions, size, wall):
    row, result = sourced_row(dimensions, dimensions["standard"], size)
    center_to_center = positive_mm(row["center_to_center_mm"], "Center-to-center")
    back_to_face = positive_mm(row["back_to_face_mm"], "Back-to-face")
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter at bevel") / 2
    wall = positive_mm(wall, "Nominal wall thickness")
    inner = outer - wall
    if not 0 < inner < outer:
        raise ValueError("The nominal wall thickness must leave an open bore")
    end_profile, bevel_angles, root_face = weld_end_profile(inner, outer, wall)
    end_depth = end_profile[-1][0]
    radius_x = center_to_center / 2
    radius_y = back_to_face - outer - end_depth
    if radius_y <= 0 or min(radius_x**2 / radius_y, radius_y**2 / radius_x) <= outer:
        raise ValueError("The weld ends and pipe diameter must fit the tabulated return envelope")

    # This half ellipse meets both tabulated dimensions independently and is tangent to the weld ends.
    stations = [(radius_x, depth, math.pi / 2, radius) for depth, radius in end_profile[:-1]]
    for i in range(129):
        angle = math.pi * i / 128
        x, y = radius_x * math.cos(angle), end_depth + radius_y * math.sin(angle)
        direction = math.atan2(radius_y * math.cos(angle), -radius_x * math.sin(angle))
        stations.append((x, y, direction, outer))
    stations.extend((-radius_x, depth, -math.pi / 2, radius) for depth, radius in reversed(end_profile[:-1]))
    mesh = annular_sweep_mesh(stations, inner)
    result.update(
        nps=size, angle_deg=180, center_to_center_mm=center_to_center, back_to_face_mm=back_to_face,
        outside_diameter_at_bevel_mm=2 * outer, bore_mm=2 * inner, wall_thickness_mm=wall,
        bend_centerline_semi_axes_mm=[radius_x, radius_y],
        weld_end_standard=dimensions["weld_end_standard"], weld_end_standard_url=dimensions["weld_end_standard_url"],
        weld_end_angles_deg=bevel_angles, root_face_mm=root_face, weld_end_depth_mm=end_depth,
        datum="Both weld ends at Y = 0 mm with their midpoint at the origin. Crown along +Y",
        representation="Round constant-bore 180 degree return with nominal weld ends for a joint without backing rings",
    )
    return mesh, result


def double_ended_weld_profile(length, end_profile):
    start = [(r, depth - length) for depth, r in end_profile]
    end = [(r, length - depth) for depth, r in reversed(end_profile)]
    return [(0, -length), *start, *end, (0, length)]


def butt_weld_junction(dimensions, size, wall, outlet_length=None, outlet_wall=None):
    standard = dimensions["standard"]
    row, result = sourced_row(dimensions, standard, size)
    cross = standard == STRAIGHT_CROSS_STANDARD
    reducing = standard == REDUCING_TEE_STANDARD
    run_length = positive_mm(row["run_center_to_end_mm"], "Run center-to-end")
    default_outlet = positive_mm(row["outlet_center_to_end_mm"], "Outlet center-to-end")
    if outlet_length is None:
        outlet_length = default_outlet
    elif row["outlet_length_recommended_only"]:
        outlet_length = positive_mm(outlet_length, "Outlet center-to-end")
    else:
        raise ValueError(f"NPS {size} has a fixed outlet center-to-end of {default_outlet:g} mm")
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter at bevel") / 2
    wall = positive_mm(wall, "Nominal wall thickness")
    inner = outer - wall
    if not 0 < inner < outer:
        raise ValueError("The nominal wall thickness must leave an open bore")
    end_profile, bevel_angles, root_face = weld_end_profile(inner, outer, wall)
    end_depth = end_profile[-1][0]
    if reducing:
        outlet_outer = positive_mm(row["outlet_outside_diameter_mm"], "Outlet outside diameter at bevel") / 2
        outlet_wall = wall if outlet_wall is None else positive_mm(outlet_wall, "Outlet nominal wall thickness")
        outlet_inner = outlet_outer - outlet_wall
        if not 0 < outlet_inner < outlet_outer < outer:
            raise ValueError("The reducing outlet must be narrower than the run and have an open bore")
        outlet_profile, outlet_angles, outlet_root = weld_end_profile(outlet_inner, outlet_outer, outlet_wall)
        result.update(
            run_nps=row["run_nps"], outlet_nps=row["outlet_nps"],
            outlet_outside_diameter_at_bevel_mm=2 * outlet_outer, outlet_bore_mm=2 * outlet_inner,
            outlet_wall_thickness_mm=outlet_wall, outlet_weld_end_angles_deg=outlet_angles,
            outlet_root_face_mm=outlet_root, outlet_weld_end_depth_mm=outlet_profile[-1][0],
        )
    else:
        if outlet_wall is not None:
            raise ValueError("An independent outlet wall requires the reducing tee dimension recipe")
        outlet_outer, outlet_inner, outlet_profile = outer, inner, end_profile
    if run_length - end_depth <= outlet_outer or outlet_length - outlet_profile[-1][0] <= outer:
        raise ValueError("The weld ends must clear the intersection of the run and outlet")

    run = double_ended_weld_profile(run_length, end_profile)
    if cross:
        outlet = double_ended_weld_profile(outlet_length, outlet_profile)
        outlet_bore_length, outlet_bore_start = 2 * outlet_length + 2, -outlet_length - 1
        datum = "Run along X and outlets along Y. Their axes intersect at the origin"
        representation = "Straight equal cross with intersecting cylindrical bores and nominal weld ends"
    else:
        outlet = [(0, 0), (outlet_outer, 0),
                  *((r, outlet_length - depth) for depth, r in reversed(outlet_profile)), (0, outlet_length)]
        outlet_bore_length, outlet_bore_start = outlet_length + 1, 0
        datum = "Run along X and outlet along +Y. Their axes intersect at the origin"
        form = "Reducing outlet" if reducing else "Straight equal"
        representation = f"{form} tee with intersecting cylindrical bores and nominal weld ends"
    run_bore = f"cyl({inner}, {2 * run_length + 2}, segs=96, z0={-run_length - 1}) | rot(0,90,0)"

    def junction_script(rotation):
        outlet_bore = f"cyl({outlet_inner}, {outlet_bore_length}, segs=96, z0={outlet_bore_start}) | {rotation}"
        # Separate cuts preserve the bore rims of cylinders with different diameters.
        bores = f"cut({run_bore}) | cut({outlet_bore})" if reducing else f"cut({run_bore} | union({outlet_bore}))"
        return (
            'units("mm")\n'
            f"component = revolve({run}, segs=96) | rot(0,90,0)"
            f" | union(revolve({outlet}, segs=96) | {rotation}) | {bores}\n"
        )

    script = junction_script("rot(-90,0,0)")
    if reducing:
        # Changing the angular sampling leaves the nominal circular geometry intact.
        script = (script, *(junction_script(f"rot(0,0,{phase}) | rot(-90,0,0)") for phase in (1.875, .9375)))
    result.update(
        nps=size, run_center_to_end_mm=run_length, outlet_center_to_end_mm=outlet_length,
        tabulated_outlet_center_to_end_mm=default_outlet,
        outlet_length_recommended_only=row["outlet_length_recommended_only"],
        outside_diameter_at_bevel_mm=2 * outer, bore_mm=2 * inner, wall_thickness_mm=wall,
        weld_end_standard=dimensions["weld_end_standard"], weld_end_standard_url=dimensions["weld_end_standard_url"],
        weld_end_angles_deg=bevel_angles, root_face_mm=root_face, weld_end_depth_mm=end_depth,
        datum=datum, representation=representation,
    )
    return script, result


def butt_weld_reducer(dimensions, size, large_wall, small_wall=None, alignment="concentric"):
    row, result = sourced_row(dimensions, BUTT_WELD_REDUCER_STANDARD, size)
    length = positive_mm(row["end_to_end_mm"], "End-to-end length")
    large = positive_mm(row["large_outside_diameter_mm"], "Large outside diameter") / 2
    small = positive_mm(row["small_outside_diameter_mm"], "Small outside diameter") / 2
    large_wall = positive_mm(large_wall, "Large-end wall thickness")
    small_wall = large_wall if small_wall is None else positive_mm(small_wall, "Small-end wall thickness")
    large_bore, small_bore = large - large_wall, small - small_wall
    if not 0 < large_bore < large or not 0 < small_bore < small < large:
        raise ValueError("Both walls must leave an open bore and the small end must have a smaller outside diameter")
    if alignment not in ("concentric", "eccentric"):
        raise ValueError("Choose concentric or eccentric alignment")

    large_end, large_angles, large_root = weld_end_profile(large_bore, large, large_wall)
    small_end, small_angles, small_root = weld_end_profile(small_bore, small, small_wall)
    land = min(3, length / 16)
    start = large_end[-1][0] + land
    end = length - small_end[-1][0] - land
    if end <= start:
        raise ValueError("The two weld ends must leave room for the reduction")
    shift = large - small if alignment == "eccentric" else 0
    stations = [(depth, 0, radius, large_bore) for depth, radius in large_end]
    stations.extend([(start, 0, large, large_bore), (end, shift, small, small_bore)])
    stations.extend((length - depth, shift, radius, small_bore) for depth, radius in reversed(small_end))
    result.update(
        alignment=alignment, large_nps=row["large_nps"], small_nps=row["small_nps"], end_to_end_mm=length,
        large_outside_diameter_at_bevel_mm=2 * large, small_outside_diameter_at_bevel_mm=2 * small,
        large_bore_mm=2 * large_bore, small_bore_mm=2 * small_bore,
        large_wall_thickness_mm=large_wall, small_wall_thickness_mm=small_wall,
        centerline_offset_mm=shift, transition_start_mm=start, transition_end_mm=end,
        weld_end_standard=dimensions["weld_end_standard"], weld_end_standard_url=dimensions["weld_end_standard_url"],
        large_weld_end_angles_deg=large_angles, small_weld_end_angles_deg=small_angles,
        large_root_face_mm=large_root, small_root_face_mm=small_root,
        large_weld_end_depth_mm=large_end[-1][0], small_weld_end_depth_mm=small_end[-1][0],
        datum="Large end centred at the origin, small end at positive Z. Eccentric offset along +X",
        representation=f"Nominal {alignment} conical reducer with circular bores and butt-weld ends",
    )
    if alignment == "concentric":
        profile = [(outer, z) for z, _, outer, _ in stations]
        profile.extend((inner, z) for z, _, _, inner in reversed(stations))
        return f'units("mm")\ncomponent = revolve({profile + profile[:1]}, segs=96)\n', None, result
    sides = 96
    ring = [(math.cos(math.tau * j / sides), math.sin(math.tau * j / sides)) for j in range(sides)]
    vertices = [
        f"v {x + radius * c:.12g} {-radius * s:.12g} {z:.12g}\n"
        for z, x, outer, inner in stations
        for radius in (outer, inner)
        for c, s in ring
    ]
    return None, "".join(vertices + annular_ring_faces(len(stations), sides)), result


def butt_weld_cap(dimensions, size, wall, length=None):
    row, result = sourced_row(dimensions, BUTT_WELD_CAP_STANDARD, size)
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter at bevel") / 2
    wall = positive_mm(wall, "Nominal wall thickness")
    inner = outer - wall
    if not 0 < inner < outer:
        raise ValueError("The nominal wall thickness must leave an open bore")
    above_limit = wall > row["wall_limit_mm"]
    field = "length_above_limit_mm" if above_limit else "length_at_or_below_limit_mm"
    tabulated_length = row[field]
    if tabulated_length is None:
        if length is None:
            raise ValueError(f"NPS {size} at this wall thickness requires an agreed --length-mm")
        length = positive_mm(length, "Agreed cap length")
    else:
        if length is not None:
            raise ValueError(f"NPS {size} at this wall thickness has a tabulated length of {tabulated_length:g} mm")
        length = tabulated_length

    weld, angles, root = weld_end_profile(inner, outer, wall)
    inner_depth = inner / 2
    skirt = length - wall - inner_depth
    if skirt <= weld[-1][0]:
        raise ValueError("The length must leave room for the ellipsoidal crown and weld end")

    inner_crown, outer_crown = [], []
    for i in range(48):
        angle = math.pi * i / 96
        cosine, sine = math.cos(angle), math.sin(angle)
        r, z = inner * cosine, skirt + inner_depth * sine
        scale = math.hypot(cosine / inner, sine / inner_depth)
        inner_crown.append((r, z))
        outer_crown.append((r + wall * cosine / inner / scale, z + wall * sine / inner_depth / scale))
    inner_crown.append((0, length - wall))
    outer_crown.append((0, length))
    profile = ([(radius, depth) for depth, radius in weld]
               + outer_crown + list(reversed(inner_crown)) + [(inner, 0), (weld[0][1], 0)])
    result.update(
        nps=size, length_mm=length, tabulated_length_mm=tabulated_length, wall_limit_mm=row["wall_limit_mm"],
        above_tabulated_wall_limit=above_limit, agreed_length=tabulated_length is None,
        outside_diameter_at_bevel_mm=2 * outer, bore_mm=2 * inner, wall_thickness_mm=wall,
        skirt_length_mm=skirt, inner_crown_depth_mm=inner_depth, head_profile_source_url=dimensions["head_profile_source_url"],
        weld_end_standard=dimensions["weld_end_standard"], weld_end_standard_url=dimensions["weld_end_standard_url"],
        weld_end_angles_deg=angles, root_face_mm=root, weld_end_depth_mm=weld[-1][0],
        datum="Open weld end at Z = 0 mm and crown along +Z",
        representation="Nominal end cap with a 2:1 ellipsoidal inner head and a normal wall offset",
    )
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def lap_joint_stub_end(dimensions, size, pattern, wall, length=None, lap_thickness=None,
                       lap_diameter=None, fillet_radius=None, weld_end="prepared"):
    row, result = sourced_row(dimensions, LAP_JOINT_STUB_END_STANDARD, size)
    if pattern not in row["length_by_pattern_mm"]:
        raise ValueError(f"{size} permits the short or long stub-end pattern")
    nominal_length = row["length_by_pattern_mm"][pattern]
    length = nominal_length if length is None else positive_mm(length,"Agreed length")
    if length < nominal_length:
        raise ValueError(f"{size} {pattern} pattern length must be at least {nominal_length:g} mm")
    wall = positive_mm(wall,"Pipe wall thickness")
    barrel = row["outside_diameter_at_bevel_mm"]
    outer = barrel/2
    inner = outer-wall
    if not 0 < inner < outer:
        raise ValueError("The nominal wall thickness must leave an open bore")
    t = wall if lap_thickness is None else positive_mm(lap_thickness,"Lap thickness")
    if t < wall:
        raise ValueError("Lap thickness must be at least the nominal pipe wall thickness")
    nominal_g = row["lap_outside_diameter_mm"]
    nominal_r = row["fillet_radius_mm"]
    g = nominal_g if lap_diameter is None else positive_mm(lap_diameter,"Lap diameter")
    r = nominal_r if fillet_radius is None else positive_mm(fillet_radius,"Lap fillet radius")
    if not 0 <= round(nominal_g-g,12) <= row["lap_diameter_negative_tolerance_mm"]:
        raise ValueError(f"{size} lap diameter is outside its permitted tolerance")
    if not 0 <= round(nominal_r-r,12) <= row["fillet_radius_negative_tolerance_mm"]:
        raise ValueError(f"{size} lap fillet radius is outside its permitted tolerance")
    if weld_end == "prepared":
        end_outline, angles, root = weld_end_profile(inner,outer,wall)
    elif weld_end == "square":
        end_outline, angles, root = [(0,outer)],[],wall
    else:
        raise ValueError("Choose prepared or square stock at the weld end")
    bevel_depth = end_outline[-1][0]
    if not outer+r < g/2 or not t+r < length-bevel_depth:
        raise ValueError("The lap shoulder must leave a flat bearing land and clear the weld end")
    arc = [(outer+r*(1-math.sin(math.pi*i/32)),t+r*(1-math.cos(math.pi*i/32))) for i in range(17)]
    profile = ([(inner,0),(g/2,0),(g/2,t)] + arc
               + [(radius,length-depth) for depth,radius in reversed(end_outline)] + [(inner,length),(inner,0)])
    result.update(
        nps=size, pattern=pattern, length_mm=length, tabulated_length_mm=nominal_length,
        agreed_length_increase_mm=length-nominal_length, length_tolerance_mm=row["length_tolerance_mm"],
        outside_diameter_at_bevel_mm=barrel, barrel_outside_diameter_range_mm=row["barrel_outside_diameter_range_mm"],
        wall_thickness_mm=wall, bore_mm=2*inner, lap_thickness_mm=t,
        lap_thickness_positive_tolerance_mm=row["lap_thickness_positive_tolerance_mm"],
        lap_outside_diameter_mm=g, lap_diameter_negative_tolerance_mm=row["lap_diameter_negative_tolerance_mm"],
        lap_fillet_radius_mm=r, fillet_radius_negative_tolerance_mm=row["fillet_radius_negative_tolerance_mm"],
        weld_end=weld_end, weld_end_angles_deg=angles, root_face_mm=root, weld_end_depth_mm=bevel_depth,
        weld_end_standard=dimensions["weld_end_standard"], weld_end_standard_url=dimensions["weld_end_standard_url"],
        tolerance_source_url=dimensions["tolerance_source_url"],
        datum="Stub axis along Z, gasket face at Z = 0 mm and the weld end at positive Z",
        representation="Lap joint stub end with a flat gasket face and a rounded lap shoulder",
    )
    return f'units("mm")\ncomponent = revolve({profile}, segs=128)\n', result


def socket_weld_end(row, size, socket_bore, socket_depth, socket_wall):
    socket_min, socket_max = row["socket_bore_range_mm"]
    socket_bore = (socket_min + socket_max) / 2 if socket_bore is None else positive_mm(socket_bore, "Socket bore")
    if not socket_min <= socket_bore <= socket_max:
        raise ValueError(f"{size} permits socket bores from {socket_min:g} to {socket_max:g} mm")
    min_depth = row["socket_depth_min_mm"]
    min_wall = row["socket_wall_average_min_mm"]
    socket_depth = min_depth if socket_depth is None else positive_mm(socket_depth, "Socket depth")
    socket_wall = min_wall if socket_wall is None else positive_mm(socket_wall, "Socket wall")
    if socket_depth < min_depth or socket_wall < min_wall:
        raise ValueError(f"{size} requires a socket depth of at least {min_depth:g} mm "
                         f"and an average socket wall of at least {min_wall:g} mm")
    return dict(nps=row["nps"], pressure_class=row["pressure_class"],
                outside_diameter_mm=socket_bore + 2 * socket_wall, socket_bore_mm=socket_bore,
                socket_depth_mm=socket_depth, socket_wall_mm=socket_wall, socket_bore_range_mm=row["socket_bore_range_mm"],
                socket_depth_min_mm=min_depth, socket_wall_average_min_mm=min_wall,
                socket_wall_local_min_mm=row["socket_wall_local_min_mm"])


def socket_weld_coupling(dimensions, size, form, socket_bore=None, body_bore=None, socket_depth=None,
                         socket_wall=None, laying_length=None):
    row, result = sourced_row(dimensions, SOCKET_WELD_COUPLING_STANDARD, size)
    if form not in ("full", "half"):
        raise ValueError(f"Unknown coupling form: {form}")
    end = socket_weld_end(row, size, socket_bore, socket_depth, socket_wall)
    body_min, body_max = row["body_bore_range_mm"]
    body_bore = (body_min + body_max) / 2 if body_bore is None else positive_mm(body_bore, "Body bore")
    if not body_min <= body_bore <= body_max:
        raise ValueError(f"{size} permits body bores from {body_min:g} to {body_max:g} mm")
    nominal, tolerance = row["laying_lengths_mm"][form]
    laying_length = nominal if laying_length is None else positive_mm(laying_length, "Laying length")
    if not nominal - tolerance <= laying_length <= nominal + tolerance:
        raise ValueError(f"{size} {form} coupling laying length is {nominal:g} ± {tolerance:g} mm")
    socket_r, body_r = end["socket_bore_mm"] / 2, body_bore / 2
    outside = end["outside_diameter_mm"] / 2
    if body_r >= socket_r or outside - body_r < row["body_wall_min_mm"]:
        raise ValueError(f"{size} needs a positive socket shoulder and the tabulated minimum body wall")

    socket_depth = end["socket_depth_mm"]
    shoulder = socket_depth + laying_length
    length = shoulder + socket_depth if form == "full" else shoulder
    inner = [(body_r, shoulder), (body_r, socket_depth), (socket_r, socket_depth), (socket_r, 0)]
    if form == "full":
        inner = [(socket_r, length), (socket_r, shoulder), *inner]
    profile = [(outside, 0), (outside, length), *inner, (outside, 0)]
    result.update(
        **end, form=form, length_mm=length, body_bore_mm=body_bore, body_wall_mm=outside - body_r,
        body_bore_range_mm=row["body_bore_range_mm"], body_wall_min_mm=row["body_wall_min_mm"],
        body_wall_source_url=dimensions["body_wall_source_url"],
        laying_length_mm=laying_length, laying_length_tolerance_mm=tolerance,
        socket_bottom_positions_mm=[socket_depth, shoulder] if form == "full" else [socket_depth],
        datum="First socket entrance Z = 0 mm, concentric bore on Z",
        representation=f"Nominal socket-weld {form} coupling with concentric bores and square end flats",
    )
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def socket_weld_cap(dimensions, size, socket_bore=None, socket_depth=None, socket_wall=None, end_wall=None):
    row, result = sourced_row(dimensions, SOCKET_WELD_CAP_STANDARD, size)
    end = socket_weld_end(row, size, socket_bore, socket_depth, socket_wall)
    minimum = row["end_wall_min_mm"]
    end_wall = minimum if end_wall is None else positive_mm(end_wall, "End wall")
    if end_wall < minimum:
        raise ValueError(f"{size} requires an end wall of at least {minimum:g} mm")
    depth = end["socket_depth_mm"]
    length = depth + end_wall
    outside, inside = end["outside_diameter_mm"] / 2, end["socket_bore_mm"] / 2
    profile = [(outside, 0), (outside, length), (0, length), (0, depth), (inside, depth), (inside, 0), (outside, 0)]
    result.update(
        **end, length_mm=length, end_wall_mm=end_wall, end_wall_min_mm=minimum, socket_bottom_mm=depth,
        datum="Socket entrance Z = 0 mm, concentric blind bore on Z",
        representation="Nominal socket-weld cap with flat blind socket and outside end faces",
    )
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def stepped_sweep_mesh(outer, inner):
    sides = 96
    ring = [(math.cos(math.tau * j / sides), math.sin(math.tau * j / sides)) for j in range(sides)]
    vertices = []
    for x, y, direction, radius in outer + inner:
        nx, ny = math.sin(direction), -math.cos(direction)
        vertices.extend(f"v {x + radius * c * nx:.12g} {y + radius * c * ny:.12g} {radius * s:.12g}\n" for c, s in ring)
    faces = []
    inner_start = len(outer) * sides
    outer_end, inner_end = inner_start - sides, inner_start + (len(inner) - 1) * sides
    for j in range(1, sides + 1):
        k = j % sides + 1
        faces.append(f"f {j} {k} {inner_start+k} {inner_start+j}\n")
        for start in range(0, outer_end, sides):
            faces.append(f"f {start+j} {start+sides+j} {start+sides+k} {start+k}\n")
        for start in range(inner_start, inner_end, sides):
            faces.append(f"f {start+j} {start+k} {start+sides+k} {start+sides+j}\n")
        faces.append(f"f {outer_end+j} {inner_end+j} {inner_end+k} {outer_end+k}\n")
    return "".join(vertices + faces)


def socket_elbow_mesh(bottom, depth, bend, angle, body_r, body_outer, socket_r, collar, *, converge_collars=False):
    entrance = bottom + depth
    tangent = bend * math.tan(angle / 2)
    count = round(64 * angle / (math.pi / 2))
    curve = [(-tangent + bend * math.sin(direction), bend * (1 - math.cos(direction)), direction)
             for direction in (angle * i / count for i in range(count + 1))]
    ca, sa = math.cos(angle), math.sin(angle)

    def stations(end_profile, curve_r):
        return ([(-distance, 0, 0, radius) for distance, radius in end_profile]
                + [(*station, curve_r) for station in curve]
                + [(distance * ca, distance * sa, angle, radius) for distance, radius in reversed(end_profile)])

    if not converge_collars:
        outside = stations([(entrance, collar), (bottom, collar)], body_outer)
        inside = stations([(entrance, socket_r), (bottom, socket_r), (bottom, body_r)], body_r)
        return None, stepped_sweep_mesh(outside, inside)

    # Construct one joined casting where the outside collars cross the angle bisector.
    overlap = min((bottom - tangent) / 4, depth / 8, .25)
    outer_core = stations([(bottom + overlap, body_outer)], body_outer)
    inner_core = stations([(bottom + overlap, body_r)], body_r)
    mesh = stepped_sweep_mesh(outer_core, inner_core)
    # The collar base overlaps the modelled body wall while clearing the body bore.
    relief = min((body_outer - body_r) / 8, (socket_r - body_r) / 8, .05)
    lip = [(body_outer - relief, tangent + overlap), (collar, bottom), (collar, entrance),
           (body_r + relief, entrance), (body_r + relief, tangent + overlap), (body_outer - relief, tangent + overlap)]
    # Fill the crotch between the toroidal body and intersecting collars.
    # The arc edge of the web lies inside the wall while staying clear of the bore.
    wall = body_outer - body_r
    throat = bottom / math.tan(angle / 2)
    bridge_height = min(wall / 3, max(.1, math.sqrt(max(0, collar**2 - throat**2)) / 2))
    sine, cosine = math.sin(angle / 2), math.cos(angle / 2)
    extension = min(depth / 8, wall / 3)
    pad = min(depth / 4, wall)
    tip_x, tip_y = -bottom - sine * extension, throat + cosine * extension
    root = bend - body_outer + wall / 3
    bridge = [(-tangent + root * math.sin(d), bend - root * math.cos(d))
              for d in (angle * i / 32 for i in range(33))]
    bridge.extend([(tip_x + cosine * pad, tip_y + sine * pad),
                   (tip_x - cosine * pad, tip_y - sine * pad)])
    rotations = ("rot(0,-90,0)", f"rot(0,90,0) | rot(0,0,{math.degrees(angle)})")
    scripts = []
    for phase in (0, 1.875, .9375):
        body = 'units("mm")\ncomponent = load("profile.obj")'
        for orient in rotations:
            body += f" | union(revolve({lip},segs=96) | rot(0,0,{phase}) | {orient})"
        body += f" | union(extrude2d({bridge},{-bridge_height},{bridge_height}))"
        for orient in rotations:
            body += f" | cut(cyl({socket_r},{depth + 1},segs=96,z0={bottom}) | rot(0,0,{phase}) | {orient})"
        scripts.append(body + "\n")
    return tuple(scripts), mesh


def malleable_threaded_dimensions(dimensions, size, bore_mode, body_bore, wall):
    size = size.strip().replace(" ","-")
    row,result = sourced_row(dimensions,MALLEABLE_THREADED_ELBOW_STANDARD,size)
    lower,upper = row["body_bore_range_mm"]
    body_bore = (lower+upper)/2 if body_bore is None else positive_mm(body_bore,"Body bore")
    if not lower <= body_bore <= upper:
        raise ValueError(f"Body bore must be {lower:g} to {upper:g} mm for NPS {size}")
    body_r = body_bore/2
    nominal_wall = row["wall_nominal_mm"]
    wall = nominal_wall if wall is None else positive_mm(wall,"Body wall")
    if wall < .9*nominal_wall:
        raise ValueError(f"Body wall must be at least {.9*nominal_wall:g} mm for NPS {size}")
    outer_r = body_r+wall
    depth = row["thread_minimum_mm"]
    band_width = row["band_width_minimum_mm"]
    pitch = 25.4/row["npt_threads_per_inch"]
    pitch_diameter = row["npt_pitch_diameter_at_face_in"]*25.4
    height = dimensions["npt_basic_thread_height_over_pitch"]*pitch
    face_r = (pitch_diameter+{"minor":-height,"pitch":0,"major":height}[bore_mode])/2
    small_r = face_r-depth/(2*dimensions["npt_diameter_taper"])
    band_r = max(row["band_diameter_minimum_mm"]/2,outer_r+.08*pitch,face_r+wall)
    result.update(row,source_url=dimensions["table_url"],npt_source_url=dimensions["npt_source_url"],
                  body_bore_mm=body_bore,body_wall_mm=wall,band_outside_diameter_mm=2*band_r,
                  band_width_mm=band_width,thread_mode=bore_mode,npt_pitch_mm=pitch,
                  npt_pitch_diameter_at_face_mm=pitch_diameter,npt_bore_at_face_mm=2*face_r,
                  npt_bore_at_thread_end_mm=2*small_r,thread_depth_mm=depth)
    return result


def malleable_threaded_elbow(dimensions, size, angle, bore_mode="pitch", body_bore=None, wall=None, bend=None):
    result = malleable_threaded_dimensions(dimensions,size,bore_mode,body_bore,wall)
    if str(angle) not in result["center_to_end_mm"]:
        raise ValueError(f"NPS {size} has no listed {angle} degree elbow")
    end = result["center_to_end_mm"][str(angle)]
    body_r = result["body_bore_mm"]/2
    outer_r = body_r+result["body_wall_mm"]
    band_r = result["band_outside_diameter_mm"]/2
    band_width = result["band_width_mm"]
    face_r,small_r = result["npt_bore_at_face_mm"]/2,result["npt_bore_at_thread_end_mm"]/2
    depth,relief = result["thread_depth_mm"],.25*result["npt_pitch_mm"]
    angle_r = math.radians(angle)
    ratio = math.tan(angle_r/2)
    max_bend = (end-depth-relief)/ratio
    bend = (outer_r+max_bend)/2 if bend is None else positive_mm(bend,"Bend radius")
    if not outer_r < bend < max_bend or band_r*ratio >= end-band_width:
        raise ValueError("The bend and collars must clear each other and leave space for the threaded ends")
    tangent = bend*ratio
    steps = angle*64//90
    angles = [angle_r*i/steps for i in range(steps+1)]
    ca,sa = math.cos(angle_r),math.sin(angle_r)

    def stations(profile, cross_radius):
        return (
            [(-distance,0,0,radius) for distance,radius in profile]
            + [(-tangent+bend*math.sin(a),bend*(1-math.cos(a)),a,cross_radius) for a in angles]
            + [(distance*ca,distance*sa,angle_r,radius) for distance,radius in reversed(profile)]
        )

    outside = stations([(end,band_r),(end-band_width,band_r),(end-band_width,outer_r)],outer_r)
    inside = stations([(end,face_r),(end-depth,small_r),(end-depth-relief,body_r)],body_r)
    mesh = stepped_sweep_mesh(outside,inside)
    result.update(angle_deg=angle,center_to_end_mm=end,bend_radius_mm=bend,
                  datum="Opening axes intersect at the origin in XY, with the first face along -X",
                  representation=f"Equal-end {angle} degree malleable iron elbow with tapered NPT {bore_mode} envelopes")
    return 'units("mm")\nElbow = load("profile.obj")\n',mesh,result


def malleable_threaded_junction(dimensions, size, form="tee", bore_mode="pitch", body_bore=None, wall=None):
    result = malleable_threaded_dimensions(dimensions,size,bore_mode,body_bore,wall)
    end = result["center_to_end_mm"]["90"]
    body_r = result["body_bore_mm"]/2
    outer_r = body_r+result["body_wall_mm"]
    band_r = result["band_outside_diameter_mm"]/2
    band_width = result["band_width_mm"]
    face_r,small_r = result["npt_bore_at_face_mm"]/2,result["npt_bore_at_thread_end_mm"]/2
    depth,relief = result["thread_depth_mm"],.25*result["npt_pitch_mm"]
    if not max(band_r,outer_r) < end-band_width or max(body_r,small_r) >= end-depth:
        raise ValueError("The intersecting body bores and outside bands must clear the opposite opening")
    taper = 1/(2*dimensions["npt_diameter_taper"])
    outside = [(0,band_r),(band_width,band_r),(band_width,outer_r)]
    bore = [(0,face_r+taper),(1,face_r),(depth+1,small_r),(depth+1+relief,body_r)]
    run = double_ended_weld_profile(end,outside)
    run_bore = double_ended_weld_profile(end+1,bore)
    branch,branch_bore = run,run_bore
    if form == "tee":
        branch = [(0,0),(outer_r,0),(outer_r,end-band_width),(band_r,end-band_width),(band_r,end),(0,end)]
        branch_bore = [(0,0),(body_r,0),(body_r,end-depth-relief),(small_r,end-depth),
                       (face_r+taper,end+1),(0,end+1)]
    scripts = []
    for phase in (0,1.875,.9375):
        rotation = f"rot(0,0,{phase}) | rot(-90,0,0)"
        scripts.append(
            'units("mm")\n'
            f"Fitting = revolve({run},segs=96) | rot(0,90,0)"
            f" | union(revolve({branch},segs=96) | {rotation})"
            f" | cut(revolve({run_bore},segs=96) | rot(0,90,0))"
            f" | cut(revolve({branch_bore},segs=96) | {rotation})\n"
        )
    result.update(form=form,center_to_end_mm=end,ports=3 if form=="tee" else 4,
                  datum="Run along X and branch openings along Y",
                  representation=f"Equal-end malleable iron {form} with tapered NPT {bore_mode} envelopes")
    return tuple(scripts),result


def cast_threaded_coupling_mesh(length, left, right, taper):
    a_depth,b_depth = (port["thread_depth_mm"] for port in (left,right))
    a_relief,b_relief = (.25*port["npt_pitch_mm"] for port in (left,right))
    a_body,b_body = a_depth+a_relief,length-b_depth-b_relief
    a_width,b_width = (port["band_width_mm"] for port in (left,right))
    a_band,b_band = (port["band_outside_diameter_mm"]/2 for port in (left,right))
    bend_in = min(a_width/3,(length-a_width-b_width)/4)
    bend_out = min(b_width/3,(length-a_width-b_width)/4)
    if not 0 < a_body < b_body < length or min(bend_in,bend_out) <= 0:
        raise ValueError("The coupling length must leave space for both threaded ports and their end bands")

    def blend(a,b,t):
        return a+(b-a)*t

    def inner_at(z, port, depth, relief):
        face = port["npt_bore_at_face_mm"]/2
        if z <= depth:
            return face-z/(2*taper)
        return blend(port["npt_bore_at_thread_end_mm"]/2,port["body_bore_mm"]/2,(z-depth)/relief)

    stations = sorted({round(z,10) for z in (
        0,a_width,a_width+bend_in,a_depth,a_body,length-b_width-bend_out,
        length-b_width,b_body,length-b_depth,length,
        *((a_body+(b_body-a_body)*i/16) for i in range(1,16)),
    )})
    vertices = []
    tolerance = 1e-9
    for z in stations:
        t = min(1,max(0,(z-a_body)/(b_body-a_body)))
        body_bore = blend(left["body_bore_mm"],right["body_bore_mm"],t)/2
        if z <= a_body+tolerance:
            bore = inner_at(z,left,a_depth,a_relief)
        elif z >= b_body-tolerance:
            bore = inner_at(length-z,right,b_depth,b_relief)
        else:
            bore = body_bore
        core = body_bore+blend(left["body_wall_mm"],right["body_wall_mm"],t)
        ridge = blend(a_band,b_band,t)
        land = min(1,max(0,(z-a_width)/bend_in),max(0,(length-b_width-z)/bend_out))
        base = blend(ridge,core,land)
        rib_thickness = blend(left["rib_thickness_mm"],right["rib_thickness_mm"],t)
        crest = math.asin(rib_thickness/(2*ridge))
        flank = crest+math.radians(2)
        arc = [(-math.pi/4+(math.pi/4-flank)*i/8,base) for i in range(8)]
        sector = arc+[(-flank,base),(-crest,ridge),(0,ridge),(crest,ridge),(flank,base)]
        sector.extend((-a,r) for a,r in reversed(arc[1:]))
        outline = [(a+q*math.pi/2,r) for q in range(4) for a,r in sector]
        for section in (outline,[(a,bore) for a,_ in outline]):
            vertices.extend(f"v {r*math.cos(a):.15g} {r*math.sin(a):.15g} {z:.15g}\n" for a,r in section)
    return "".join(vertices+annular_ring_faces(len(stations),len(outline)))


def malleable_threaded_coupling(dimensions, size, reduced_size=None, length=None, bore_mode="pitch"):
    left = malleable_threaded_dimensions(dimensions,size,bore_mode,None,None)
    size = left["size"]
    reduced_size = size if reduced_size is None else reduced_size.strip().replace(" ","-")
    reducing = size != reduced_size
    if reducing and reduced_size not in left["reduced_sizes"]:
        raise ValueError("The first size must be the larger opening of a listed concentric reduction")
    right = malleable_threaded_dimensions(dimensions,reduced_size,bore_mode,None,None) if reducing else left
    nominal = left["reducing_length_mm" if reducing else "straight_length_mm"]
    tolerance = left["end_to_end_tolerance_mm"]
    length = nominal if length is None else positive_mm(length,"Coupling length")
    if not nominal-tolerance-1e-10 <= length <= nominal+tolerance+1e-10:
        raise ValueError(f"Coupling length must be {nominal:g} ± {tolerance:g} mm")
    mesh = cast_threaded_coupling_mesh(length,left,right,dimensions["npt_diameter_taper"])
    result = dict(standard=MALLEABLE_THREADED_ELBOW_STANDARD,size=size,reduced_size=reduced_size,
                  source=left["source"],source_url=dimensions["table_url"],npt_source_url=dimensions["npt_source_url"],
                  length_mm=length,nominal_length_mm=nominal,length_tolerance_mm=tolerance,thread_mode=bore_mode,
                  ends=[{k:port[k] for k in ("size","npt_bore_at_face_mm","npt_bore_at_thread_end_mm",
                                             "body_bore_mm","body_wall_mm","rib_thickness_mm",
                                             "band_outside_diameter_mm","band_width_mm","thread_depth_mm")}
                        for port in (left,right)],
                  datum="Large or first opening at Z = 0 mm, with both openings concentric on Z",
                  representation=f"Cast {'concentric reducing' if reducing else 'straight'} coupling with four ribs and smooth tapered NPT envelopes")
    return 'units("mm")\nCoupling = load("profile.obj")\n',mesh,result


def malleable_threaded_cap(dimensions, size, top="rounded", interior="recessed", height=None, bore_mode="pitch"):
    result = malleable_threaded_dimensions(dimensions,size,bore_mode,None,None)
    minimum = result["minimum_height_mm"]
    height = minimum if height is None else positive_mm(height,"Cap height")
    if height < minimum:
        raise ValueError(f"Cap height must be at least {minimum:g} mm")
    wall = result["body_wall_mm"]
    flat = top=="flat"
    if flat and result["flat_top_wall_mm"] is None:
        raise ValueError("This size has no flat-top wall in Table 8.1-1")
    top_wall = result["flat_top_wall_mm"] if flat else wall
    recessed = interior=="recessed"
    depth = result["thread_minimum_mm" if recessed else "minimum_useful_thread_mm"]
    pitch = result["npt_pitch_mm"]
    if height-depth-top_wall <= .5*pitch:
        raise ValueError("The cap height must provide a blind end above the thread")
    body = result["body_bore_mm"]/2
    outer = body+wall
    band = result["band_outside_diameter_mm"]/2
    band_width = result["band_width_mm"]
    face = result["npt_bore_at_face_mm"]/2
    thread_root = face-depth/(2*dimensions["npt_diameter_taper"])
    angles = [math.pi*i/48 for i in range(25)]
    if flat:
        rise = min(.8*wall,(height-depth)/4,outer/6)
        outside = [((outer-rise)+rise*math.cos(a),height-rise+rise*math.sin(a)) for a in angles]
        outside.append((0,height))
    else:
        rise = min(max(1.7*wall,.19*outer),.52*(height-depth))
        outside = [(outer*math.cos(a),height-rise+rise*math.sin(a)) for a in angles[:-1]]+[(0,height)]
    if recessed:
        apex = height-top_wall
        lead = depth+.25*pitch
        start = min(apex,(max(lead,height-rise-wall*.5)+apex)/2)
        crown = ([(body,start),(0,apex)] if flat else
                 [(body*math.cos(a),start+(apex-start)*math.sin(a)) for a in angles[:-1]]+[(0,apex)])
        if flat:
            crown.insert(1,(body,apex))
        inside = [(face,0),(thread_root,depth),(body,lead),*crown]
    else:
        apex = depth
        inside = [(face,0),(thread_root,depth),(0,depth)]
    runout = min(.2*band_width,(height-rise-band_width)/2)
    profile = [(band,0),(band,band_width),(outer,band_width+runout),*outside,*reversed(inside),(band,0)]
    script = f'Cap = revolve({profile},segs=96)'
    rib = result["rib_thickness_mm"]
    if rib:
        tip = math.sqrt(band**2-(rib/2)**2)
        root = outer-wall/5
        crest = height-rise
        rib_outline = [
            (root,.8*band_width),(tip,.8*band_width),(tip,band_width+runout),
            (outer+min(.25*wall,(tip-outer)/2),.7*crest+.3*band_width),
            (outer-.05*wall,crest),(root,crest),
        ]
        tool = f"extrude2d({rib_outline},{-rib/2},{rib/2}) | rot(90,0,0)"
        for angle in (0,90,180,270):
            script += f" | union({tool} | rot(0,0,{angle}))"
    result.update(top_form=top,interior_form=interior,height_mm=height,blind_depth_mm=apex,
                  finished_top_wall_mm=height-apex,thread_depth_mm=depth,npt_bore_at_thread_end_mm=2*thread_root,
                  rib_count=4 if rib else 0,datum="Open face at Z = 0 mm with blind cavity along Z",
                  representation=f"Cast Class 150 {top} cap with a {interior} bore and a smooth tapered NPT envelope")
    return f'units("mm")\n{script}\n',result


def external_npt_envelope(dimensions, row, length, envelope):
    pitch = 25.4/row["npt_threads_per_inch"]
    diameter = row["npt_pitch_diameter_at_small_end_in"]*25.4
    thread_height = dimensions["npt_basic_thread_height_over_pitch"]*pitch
    taper = 2*dimensions["npt_diameter_taper"]
    start = (diameter+{"minor":-thread_height,"pitch":0,"major":thread_height}[envelope])/2
    return start,start+length/taper,(diameter-thread_height)/2,pitch


def square_pipe_plug(dimensions, size, form="solid", envelope="major", length=None, head_height=None):
    row,result = sourced_row(dimensions,SQUARE_PIPE_PLUG_STANDARD,size.strip().replace(" ","-"))
    min_thread,min_head = row["minimum_thread_length_mm"],row["minimum_head_height_mm"]
    length = min_thread if length is None else positive_mm(length,"Thread length")
    head = min_head if head_height is None else positive_mm(head_height,"Head height")
    if length < min_thread or head < min_head:
        raise ValueError(f"NPS {size} requires at least {min_thread:g} mm of thread and a {min_head:g} mm head")
    wall = row["core_wall_mm"]
    if form=="cored" and wall is None:
        raise ValueError(f"NPS {size} only has a solid square-head form")
    flats = row["head_flats_in"]*25.4
    start,end,root,pitch = external_npt_envelope(dimensions,row,length,envelope)
    overlap = min(.12*head,.4*pitch)
    external = [(start,0),(end,length),(end,length+overlap)]
    script = f'Plug = revolve({external},segs=96) | union(box({flats},{flats},{head},z0={length}))'
    core_floor = None
    if form=="cored":
        mouth = root-.78*wall
        shoulder_z = length-.2*wall
        inner = root+shoulder_z/(2*dimensions["npt_diameter_taper"])-wall
        core = [(mouth,-1),(mouth,0),(root-wall,.28*wall),
                (inner,shoulder_z),(inner,shoulder_z+.18*wall)]
        core_flats = flats-2*wall
        core_floor = length+head-wall
        core_start = shoulder_z-.15*wall
        script += (
            f" | cut(revolve({core},segs=96))"
            f" | cut(box({core_flats},{core_flats},{core_floor-core_start},z0={core_start}))"
        )
    result.update(row,source_url=dimensions["table_url"],npt_source_url=dimensions["npt_source_url"],form=form,
                  thread_envelope=envelope,length_mm=length,head_height_mm=head,head_flats_mm=flats,pitch_mm=pitch,
                  thread_tip_diameter_mm=2*start,thread_shoulder_diameter_mm=2*end,core_floor_mm=core_floor,
                  datum="Small end at Z = 0 mm, with head above the tapered thread",
                  representation=f"{form.capitalize()} square-head pipe plug with a smooth tapered {envelope} NPT envelope")
    return f'units("mm")\n{script}\n',result


def lug_pipe_plug(dimensions, size, form="square-lugs", envelope="major", length=None, lug_height=None, gap=None):
    row,result = sourced_row(dimensions,LUG_PIPE_PLUG_STANDARD,size)
    min_thread,min_head,min_gap = (row[k] for k in ("minimum_thread_length_mm","minimum_lug_height_mm","minimum_lug_gap_mm"))
    length = min_thread if length is None else positive_mm(length,"Thread length")
    head = min_head if lug_height is None else positive_mm(lug_height,"Lug height")
    gap = min_gap if gap is None else positive_mm(gap,"Lug gap")
    if length < min_thread or head < min_head or gap < min_gap:
        raise ValueError(f"NPS {size} requires thread length {min_thread:g}, lug height {min_head:g} and gap {min_gap:g} mm or greater")
    start,end,root,pitch = external_npt_envelope(dimensions,row,length,envelope)
    wall = row["core_wall_mm"]
    top = length-wall
    inset = end-.18*wall
    half_gap = gap/2
    square_space = inset/math.sqrt(2)-half_gap
    if square_space <= .25*wall:
        raise ValueError("The lug gap must leave room for all four tool faces")
    taper = 2*dimensions["npt_diameter_taper"]
    mouth = root-.82*wall
    core = [(mouth,-1),(mouth,0),(root-wall,.25*wall),(root+top/taper-wall,top)]
    body = f"revolve({[(start,0),(end,length)]},segs=96) | cut(revolve({core},segs=96))"
    overlap = min(.4*pitch,.17*wall)
    side = .74*square_space if form=="square-lugs" else inset-half_gap
    centre = half_gap+side/2
    lug = f"box({side},{side},{head+overlap},z0={length-overlap}) | move({centre},{centre},0)"
    if form=="slotted":
        lug += f" | intersect(cyl({inset},{head+2*overlap},segs=96,z0={length-1.5*overlap}))"
    for angle in (0,90,180,270):
        body += f" | union({lug} | rot(0,0,{angle}))"
    result.update(row,source_url=dimensions["table_url"],npt_source_url=dimensions["npt_source_url"],form=form,
                  thread_envelope=envelope,length_mm=length,lug_height_mm=head,lug_gap_mm=gap,pitch_mm=pitch,
                  thread_tip_diameter_mm=2*start,thread_shoulder_diameter_mm=2*end,core_floor_mm=top,
                  datum="Small end at Z = 0 mm and tool slots parallel to X and Y",
                  representation=f"Cored {form} pipe plug with a smooth tapered {envelope} NPT envelope")
    return f'units("mm")\nPlug = {body}\n',result


def countersunk_pipe_plug(dimensions, size, drive=None, envelope="major", length=None, socket_depth=None):
    row,result = sourced_row(dimensions,COUNTERSUNK_PIPE_PLUG_STANDARD,size.strip().replace(" ","-"))
    minimum = row["minimum_thread_length_mm"]
    length = minimum if length is None else positive_mm(length,"Thread length")
    if length < minimum:
        raise ValueError(f"NPS {size} requires at least {minimum:g} mm of thread")
    if drive is None:
        drive = "square" if row["square_socket_in"] is not None else "hex"
    socket_in = row[f"{drive}_socket_in"]
    if socket_in is None:
        raise ValueError(f"NPS {size} has no listed {drive} socket")
    flats = 25.4*socket_in
    floor = row["floor_wall_mm"]
    max_depth = length-floor
    socket_depth = max_depth if socket_depth is None else positive_mm(socket_depth,"Drive socket depth")
    if socket_depth > max_depth+1e-10:
        raise ValueError(f"Drive socket depth must leave a {floor:g} mm floor")
    floor = length-socket_depth
    start,end,root,pitch = external_npt_envelope(dimensions,row,length,envelope)
    corners = flats/(math.sqrt(2) if drive=="square" else math.sqrt(3))
    if corners >= root+floor/(2*dimensions["npt_diameter_taper"]):
        raise ValueError("The drive socket must fit within the thread root")
    socket = (f"box({flats},{flats},{socket_depth+1},z0={floor})" if drive=="square"
              else f"cyl({corners},{socket_depth+1},segs=6,z0={floor})")
    result.update(row,source_url=dimensions["table_url"],npt_source_url=dimensions["npt_source_url"],drive=drive,
                  thread_envelope=envelope,length_mm=length,socket_flats_mm=flats,socket_depth_mm=socket_depth,
                  socket_floor_mm=floor,pitch_mm=pitch,thread_tip_diameter_mm=2*start,thread_shoulder_diameter_mm=2*end,
                  datum="Small end at Z = 0 mm with the countersunk socket at the large end",
                  representation=f"Countersunk pipe plug with a blind {drive} socket and a smooth tapered {envelope} NPT envelope")
    return f'units("mm")\nPlug = revolve({[(start,0),(end,length)]},segs=96) | cut({socket})\n',result


def reducing_pipe_bushing(dimensions, size, head="hex", envelope="pitch", external_length=None, internal_length=None,
                           head_height=None):
    size = size.lower().replace("×","x").replace(" x ","x").strip()
    row,result = sourced_row(dimensions,REDUCING_PIPE_BUSHING_STANDARD,size)
    external = row["external_length_mm"] if external_length is None else positive_mm(external_length,"External thread length")
    internal = row["thread_depth_mm"] if internal_length is None else positive_mm(internal_length,"Internal thread length")
    height = row["head_height_mm"] if head_height is None else positive_mm(head_height,"Head height")
    if external < row["external_length_mm"] or internal < row["thread_depth_mm"] or height < row["head_height_mm"]:
        raise ValueError("Both thread lengths and the head height must reach the Table 7-4 minima")
    total = external+height
    if internal > total:
        raise ValueError("Internal thread length cannot exceed the bushing length")
    male,female = (dimensions["npt_sizes"][row[k]] for k in ("external_size","internal_size"))
    start,end,root,_ = external_npt_envelope(dimensions,male,external,envelope)
    female_pitch = 25.4/female["npt_threads_per_inch"]
    female_height = dimensions["npt_basic_thread_height_over_pitch"]*female_pitch
    pitch_diameter = 25.4*female["npt_pitch_diameter_at_face_in"]
    mouth = (pitch_diameter+{"minor":-female_height,"pitch":0,"major":female_height}[envelope])/2
    taper = 2*dimensions["npt_diameter_taper"]
    far_end = total-internal
    shoulder = mouth-internal/taper
    wall = row["core_wall_mm"]
    head_flats = row["outside_head_flats_mm"] or row["inside_head_flats_mm"]
    if head_flats/2 <= mouth or min(start, end) <= shoulder:
        raise ValueError("The chosen envelopes must leave metal at the bore and head")
    # Keep the tip on the small end of the external taper and flare only the listed cored designs.
    core_radius = root-wall if wall is not None else shoulder
    if row["retain_thread_root_bore"]:
        core_radius = min(core_radius,(pitch_diameter+female_height)/2)
    if far_end <= 1e-10:
        core_radius = shoulder
        inside = [(shoulder-1/taper,-1),(shoulder,0),(mouth+1/taper,total+1)]
    else:
        inside = [(core_radius,-1),(core_radius,0),(shoulder,far_end),(mouth+1/taper,total+1)]
    if not 0 < core_radius < start:
        raise ValueError("The cored radius must leave a positive exterior wall")
    overlap = min(.35,height/8)
    sides = 6 if head=="hex" else 8
    corner = head_flats/(2*math.cos(math.pi/sides))
    script = (
        'units("mm")\n'
        f"Bushing = revolve({[(start,0),(end,external),(end,external+overlap)]},segs=96)"
        f" | union(cyl({corner},{height},segs={sides},z0={external}))"
        f" | cut(revolve({inside},segs=96))\n"
    )
    location = "outside" if row["outside_head_flats_mm"] is not None else "inside"
    table_url = dimensions["table_url"].split("#",1)[0]+f'#page={row["table_page"]}'
    result.update(row,source_url=table_url,npt_source_url=dimensions["npt_source_url"],head=head,head_location=location,
                  thread_envelope=envelope,length_mm=total,external_thread_length_mm=external,
                  internal_thread_length_mm=internal,head_height_mm=height,head_flats_mm=head_flats,
                  thread_tip_diameter_mm=2*start,thread_shoulder_diameter_mm=2*end,
                  female_port_diameter_mm=2*mouth,female_thread_end_mm=far_end,
                  female_thread_end_diameter_mm=2*shoulder,core_tip_diameter_mm=2*core_radius,
                  datum="External small end at Z = 0 mm and female face at the upper end",
                  representation=f"Reducing pipe bushing with an {location} {head} head and smooth tapered NPT envelopes")
    return script,result


def pipe_locknut(dimensions, size, material="malleable", stock="cast", head="hex", bore_mode="pitch", height=None):
    row,result = sourced_row(dimensions,PIPE_LOCKNUT_STANDARD,size.strip().replace(" ","-"))
    if head=="octagon" and result["size"]!="4":
        raise ValueError("Table 7-5 specifies the octagon option for NPS 4")
    flats = row["cast_iron_flats_mm"] if material=="cast-iron" else row["malleable_or_ductile_flats_mm"]
    if stock=="bar":
        if row["hex_bar_flats_in"] is None or material=="cast-iron":
            raise ValueError(f"NPS {size} has no listed bar-stock hexagon for this material")
        flats = 25.4*row["hex_bar_flats_in"]
    if flats is None:
        raise ValueError(f"NPS {size} has no listed cast-iron width")
    minimum = row["minimum_thickness_mm"]
    height = minimum if height is None else positive_mm(height,"Locknut thickness")
    if height < minimum:
        raise ValueError(f"Locknut thickness must be at least {minimum:g} mm")
    low,high = row["npsl_pitch_range_in"]
    bore_in = {"minor":row["npsl_minimum_minor_in"],"pitch-min":low,"pitch":(low+high)/2,"pitch-max":high}[bore_mode]
    bore = 25.4*bore_in/2
    recess = row["minimum_recess_diameter_mm"]/2
    depth = row["recess_depth_mm"]
    sides = 6 if head=="hex" else 8
    corner = flats/(2*math.cos(math.pi/sides))
    tool = [(recess,-1),(recess,0),(bore,depth),(bore,height+1)]
    script = f'units("mm")\nLocknut = cyl({corner},{height},segs={sides},z0=0) | cut(revolve({tool},segs=96))\n'
    result.update(row,source_url=dimensions["table_url"],npsl_source_url=dimensions["npsl_source_url"],head=head,
                  material=material,stock=stock,thickness_mm=height,flats_mm=flats,bore_mode=bore_mode,
                  npsl_bore_mm=2*bore,pitch_mm=25.4/row["threads_per_inch"],
                  datum="Packing face at Z = 0 mm and straight bore along Z",
                  representation=f"Straight NPSL {head} pipe locknut with a packing recess and a smooth {bore_mode} envelope")
    return script,result


def socket_weld_elbow(dimensions, size, angle, socket_bore=None, body_bore=None, socket_depth=None, socket_wall=None,
                     center_to_bottom=None, bend_radius=None):
    row, result = sourced_row(dimensions, SOCKET_WELD_ELBOW_STANDARD, size)
    end = socket_weld_end(row, size, socket_bore, socket_depth, socket_wall)
    if str(angle) not in row["center_to_bottom_mm"]:
        raise ValueError(f"{size} permits 45 or 90 degree elbows")
    nominal = row["center_to_bottom_mm"][str(angle)]
    tolerance = row["center_to_bottom_tolerance_mm"]
    bottom = nominal if center_to_bottom is None else positive_mm(center_to_bottom, "Centre to socket bottom")
    if not nominal - tolerance <= bottom <= nominal + tolerance:
        raise ValueError(f"{size} {angle} degree centre-to-bottom is {nominal:g} ± {tolerance:g} mm")
    lower, upper = row["body_bore_range_mm"]
    body = (lower + upper) / 2 if body_bore is None else positive_mm(body_bore, "Body bore")
    if not lower <= body <= upper:
        raise ValueError(f"{size} permits body bores from {lower:g} to {upper:g} mm")
    body_r = body / 2
    g = row["body_wall_min_mm"]
    body_outer = body_r + g
    collar = end["outside_diameter_mm"] / 2
    socket_r = end["socket_bore_mm"] / 2
    if not body_r < socket_r < collar or body_outer > collar:
        raise ValueError("The bore, body wall and socket collar must leave positive material at the shoulder")
    angle_radians = math.radians(angle)
    maximum_bend = bottom / math.tan(angle_radians / 2)
    bend = (maximum_bend + body_outer) / 2 if bend_radius is None else positive_mm(bend_radius, "Centreline bend radius")
    if not body_outer < bend < maximum_bend:
        raise ValueError(f"The centreline bend radius must be greater than {body_outer:g} mm and less than {maximum_bend:g} mm")
    # The bores and outside rims of the two openings must remain separate.
    socket_depth = end["socket_depth_mm"]
    ratio = math.tan(angle_radians / 2)
    if socket_r >= maximum_bend or collar >= (bottom + socket_depth) / ratio:
        raise ValueError("The socket bores and outer entrance rims must clear the opposite end")
    converge_collars = collar >= maximum_bend
    script, mesh = socket_elbow_mesh(bottom, socket_depth, bend, angle_radians, body_r, body_outer, socket_r, collar,
                                    converge_collars=converge_collars)
    result.update(
        **end, angle_deg=angle, body_bore_mm=body, body_bore_range_mm=row["body_bore_range_mm"],
        body_wall_mm=g, body_outside_diameter_mm=2 * body_outer, center_to_bottom_mm=bottom,
        center_to_bottom_nominal_mm=nominal, center_to_bottom_tolerance_mm=tolerance,
        center_to_end_mm=bottom + socket_depth, centerline_bend_radius_mm=bend, joined_collars=converge_collars,
        datum="Socket axes intersect at the origin in XY, first socket entrance along -X",
        representation="Socket-weld elbow with flat shoulders, selected circular bend and tapered collars",
    )
    return script, mesh, result


def socket_weld_junction(dimensions, size, standard, socket_bore=None, body_bore=None, socket_depth=None,
                         socket_wall=None, center_to_bottom=None):
    row, result = sourced_row(dimensions, standard, size)
    cross = standard == SOCKET_WELD_CROSS_STANDARD
    form = "cross" if cross else "tee"
    end = socket_weld_end(row, size, socket_bore, socket_depth, socket_wall)
    nominal, tolerance = row["center_to_bottom_mm"], row["center_to_bottom_tolerance_mm"]
    bottom = nominal if center_to_bottom is None else positive_mm(center_to_bottom, "Centre to socket bottom")
    if not nominal - tolerance <= bottom <= nominal + tolerance:
        raise ValueError(f"{size} {form} centre-to-bottom is {nominal:g} ± {tolerance:g} mm")
    lower, upper = row["body_bore_range_mm"]
    body = (lower + upper) / 2 if body_bore is None else positive_mm(body_bore, "Body bore")
    if not lower <= body <= upper:
        raise ValueError(f"{size} permits body bores from {lower:g} to {upper:g} mm")
    body_r, wall = body / 2, row["body_wall_min_mm"]
    body_outer = body_r + wall
    depth = end["socket_depth_mm"]
    entrance = bottom + depth
    collar, socket_r = end["outside_diameter_mm"] / 2, end["socket_bore_mm"] / 2
    if not body_r < socket_r < bottom or not body_outer < min(collar, bottom) or collar >= entrance:
        raise ValueError("The intersecting body bores and outside rims must clear the opposite socket ends")
    transition = bottom - min(wall, (bottom - body_outer) / 2)

    outer = [(0, collar), (depth, collar), (entrance - transition, body_outer)]
    inner = [(0, socket_r), (depth + 1, socket_r), (depth + 1, body_r)]
    run = double_ended_weld_profile(entrance, outer)
    run_bore = double_ended_weld_profile(entrance + 1, inner)
    if cross:
        branch, branch_bore = run, run_bore
        datum = "Run along X and branches along Y. Socket axes intersect at the origin"
    else:
        branch = [(0, 0), (body_outer, 0), (body_outer, transition), (collar, bottom),
                  (collar, entrance), (0, entrance)]
        branch_bore = [(0, 0), (body_r, 0), (body_r, bottom), (socket_r, bottom),
                       (socket_r, entrance + 1), (0, entrance + 1)]
        datum = "Run along X and branch along +Y. Socket axes intersect at the origin"
    web = ""
    if collar >= bottom:
        lower_branch = -bottom if cross else 0
        outline = [(-bottom, lower_branch), (bottom, lower_branch), (bottom, bottom), (-bottom, bottom)]
        web = f" | union(extrude2d({outline},{-wall / 3},{wall / 3}))"
    scripts = []
    for phase in (0, 1.875, .9375):
        rotation = f"rot(0,0,{phase}) | rot(-90,0,0)"
        scripts.append(
            'units("mm")\n'
            f"component = revolve({run},segs=96) | rot(0,90,0)"
            f" | union(revolve({branch},segs=96) | {rotation}){web}"
            f" | cut(revolve({run_bore},segs=96) | rot(0,90,0))"
            f" | cut(revolve({branch_bore},segs=96) | {rotation})\n"
        )
    result.update(
        **end, body_bore_mm=body, body_bore_range_mm=row["body_bore_range_mm"], body_wall_mm=wall,
        body_outside_diameter_mm=2 * body_outer, center_to_bottom_mm=bottom, center_to_bottom_nominal_mm=nominal,
        center_to_bottom_tolerance_mm=tolerance, center_to_end_mm=entrance, joined_collars=bool(web),
        datum=datum, representation=f"Equal socket-weld {form} with flat socket shoulders and tapered forged collars",
    )
    return tuple(scripts), result


def fabric_bar_positions(dimension, pitch, overhangs, radius, label):
    start, end = [positive_mm(overhang, f"{label} end overhang") for overhang in overhangs]
    span_count = (dimension - start - end) / pitch
    spans = round(span_count)
    if min(start, end) < radius or spans < 1 or not math.isclose(span_count, spans, rel_tol=0, abs_tol=1e-8):
        raise ValueError(f"{label} overhangs must clear the bars and leave one or more full pitches")
    return [start + index * pitch for index in range(spans + 1)]


def welded_fabric(dimensions, size, length=None, width=None, longitudinal_overhangs=None, transverse_overhangs=None):
    row, result = sourced_row(dimensions, WELDED_FABRIC_SERIES, size)
    stock_length, stock_width = dimensions["stock_length_mm"], dimensions["stock_width_mm"]
    length = stock_length if length is None else positive_mm(length, "Fabric cut length")
    width = stock_width if width is None else positive_mm(width, "Fabric cut width")
    if length > stock_length or width > stock_width:
        raise ValueError(f"{size} permits cut sizes up to {stock_length:g} × {stock_width:g} mm")
    longitudinal_radius = positive_mm(row["longitudinal_diameter_mm"], "Longitudinal diameter") / 2
    transverse_radius = positive_mm(row["transverse_diameter_mm"], "Transverse diameter") / 2
    longitudinal_pitch = positive_mm(row["longitudinal_pitch_mm"], "Longitudinal bar pitch")
    transverse_pitch = positive_mm(row["transverse_pitch_mm"], "Transverse bar pitch")
    longitudinal_overhangs = row["longitudinal_overhangs_mm"] if longitudinal_overhangs is None else longitudinal_overhangs
    transverse_overhangs = row["transverse_overhangs_mm"] if transverse_overhangs is None else transverse_overhangs
    longitudinal_positions = fabric_bar_positions(width, longitudinal_pitch, transverse_overhangs,
                                                  longitudinal_radius, "Transverse")
    transverse_positions = fabric_bar_positions(length, transverse_pitch, longitudinal_overhangs,
                                                transverse_radius, "Longitudinal")
    script = ['units("mm")\n']
    for index, y in enumerate(longitudinal_positions, 1):
        script.append(f"longitudinal_{index:02d} = cyl({longitudinal_radius}, {length}, segs=32, z0=0)"
                      f" | rot(0,90,0) | move(0,{y},{longitudinal_radius})\n")
    transverse_height = 2 * longitudinal_radius + transverse_radius
    for index, x in enumerate(transverse_positions, 1):
        script.append(f"transverse_{index:02d} = cyl({transverse_radius}, {width}, segs=32, z0=0)"
                      f" | rot(-90,0,0) | move({x},0,{transverse_height})\n")
    result.update(
        fabric_class=row["fabric_class"], generally_special_order=row["generally_special_order"],
        length_mm=length, width_mm=width, thickness_mm=2 * (longitudinal_radius + transverse_radius),
        longitudinal_diameter_mm=2 * longitudinal_radius, transverse_diameter_mm=2 * transverse_radius,
        longitudinal_pitch_mm=longitudinal_pitch, transverse_pitch_mm=transverse_pitch,
        longitudinal_overhangs_mm=longitudinal_overhangs, transverse_overhangs_mm=transverse_overhangs,
        longitudinal_bar_count=len(longitudinal_positions), transverse_bar_count=len(transverse_positions),
        nominal_longitudinal_area_mm2_per_m=row["nominal_longitudinal_area_mm2_per_m"],
        nominal_transverse_area_mm2_per_m=row["nominal_transverse_area_mm2_per_m"],
        datum="X along the longitudinal wires, Y along the transverse wires, underside at Z = 0 mm",
        representation="Welded fabric layout with separate smooth bars tangent at the nominal weld positions",
    )
    return "".join(script), result


def rectangular_spring_mesh(outside, radial, axial, turns, height):
    if turns > 10000 / 64:
        raise ValueError("The rectangular-wire helix exceeds 10000 angular intervals")
    meshing_intervals = math.ceil(64 * turns)
    pitch = (height-axial) / turns
    if pitch <= axial:
        raise ValueError("The selected wire height and turn count cannot clear the adjacent turn")
    stations = [i/64 for i in range(meshing_intervals) if turns-i/64 > 1e-8] + [turns]
    inner, outer = outside/2-radial, outside/2
    section = [(inner, 0), (outer, 0), (outer, axial), (inner, axial)]
    vertices = []
    for turn in stations:
        theta = math.tau * turn
        ca, sa = math.cos(theta), math.sin(theta)
        vertices.extend(f"v {radius*ca:.12g} {radius*sa:.12g} {z+turn*pitch:.12g}\n" for radius, z in section)
    faces = ["f 1 2 3 4\n"]
    for i in range(len(stations)-1):
        for j in range(4):
            a, b = 4*i+j+1, 4*i+(j+1)%4+1
            if j == 2:
                # Align the top and bottom diagonals so the axial wire thickness stays constant.
                faces.extend((f"f {a} {a+4} {b}\n", f"f {a+4} {b+4} {b}\n"))
            else:
                faces.extend((f"f {a} {a+4} {b+4}\n", f"f {a} {b+4} {b}\n"))
    end = 4*(len(stations)-1)
    faces.append(f"f {end+1} {end+4} {end+3} {end+2}\n")
    return "".join(vertices + faces), pitch


def die_spring(dimensions, size, length, installed_height=None, coil=None):
    standard = dimensions["standard"]
    row, result = sourced_row(dimensions, standard, size)
    length = positive_mm(length, "Nominal free length")
    length_key = f"{length:g}"
    if length_key not in row["rates_by_free_length_mm"]:
        raise ValueError(f"{size} permits free lengths of {', '.join(row['rates_by_free_length_mm'])} mm")
    height = length if installed_height is None else positive_mm(installed_height, "Installed height")
    deflection = length * dimensions["maximum_operating_deflection_fraction"]
    minimum_height = length - deflection
    if height < minimum_height and math.isclose(height, minimum_height, rel_tol=0, abs_tol=1e-12):
        height = minimum_height
    if not minimum_height <= height <= length:
        raise ValueError(f"{size} installed height must lie between {minimum_height:g} and {length:g} mm")
    hole, rod = row["hole_diameter_mm"], row["rod_diameter_mm"]
    if not 0 < rod < hole:
        raise ValueError(f"{size} requires a positive guide rod smaller than the housing hole")
    color = dimensions["color"]
    finish = f" | color({', '.join(map(str, dimensions['display_rgb']))})"
    mesh = None
    if coil is None:
        profile = [(rod/2, 0), (hole/2, 0), (hole/2, height), (rod/2, height), (rod/2, 0)]
        shape = f"revolve({profile},segs=96)"
        result.update(
            representation="Annular die-spring housing and guide-rod fit envelope",
            envelope_outside_diameter_mm=hole, envelope_inside_diameter_mm=rod,
        )
    else:
        outside, radial, axial, turns = (positive_number(value, name) for value, name in
                                        zip(coil, ("Coil outside diameter (mm)", "Radial wire width (mm)",
                                                   "Axial wire height (mm)", "Turns"), strict=True))
        if outside > hole or outside-2*radial < rod or turns < 1:
            raise ValueError("The coil must clear the nominal guide rod and housing and have at least one turn")
        mesh, pitch = rectangular_spring_mesh(outside, radial, axial, turns, height)
        shape = 'load("profile.obj")'
        result.update(
            representation="Right-hand rectangular-wire helix with constant pitch and open ends",
            coil_outside_diameter_mm=outside, coil_inside_diameter_mm=outside-2*radial, wire_radial_width_mm=radial,
            wire_axial_height_mm=axial, turns=turns, axial_pitch_mm=pitch,
            detail="Coil geometry uses caller-supplied dimensions. The tabulated rate describes the ISO designation.",
        )
    result.update(
        hole_diameter_mm=hole, hole_tolerance_class="H15", rod_diameter_mm=rod, rod_tolerance_class="h15",
        nominal_free_length_mm=length, free_length_tolerance_mm=1 if length <= 89 else length/100,
        installed_height_mm=height, spring_rate_n_per_mm=row["rates_by_free_length_mm"][length_key],
        spring_rate_tolerance_percent=10, maximum_operating_deflection_mm=deflection,
        rate_class=dimensions["rate_class"], color=color, datum="Spring axis along Z, first end plane at Z = 0 mm",
    )
    return f'units("mm")\ncomponent = {shape}{finish}\n', mesh, result


def bearing_ball(dimensions, size, standard):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    radius = result["diameter_mm"] / 2
    result.update(ball_grade=row.get("ball_grade"), datum="Ball centre X = Y = Z = 0 mm",
                  representation="Nominal steel bearing ball with tessellated spherical surface")
    if "inch_size_reference" in row:
        result["inch_size_reference"] = row["inch_size_reference"]
    return f'units("mm")\ncomponent = sphere({radius}, segs=96, rings=48)\n', result


def bearing_envelope(dimensions, size, standard):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    bore = result.pop("diameter_mm")
    outside = positive_mm(row["outside_diameter_mm"], "Bearing outside diameter")
    height = positive_mm(row["width_mm"], "Bearing mounting width")
    if outside <= bore:
        raise ValueError("Bearing outside diameter must exceed its bore")
    script = (
        'units("mm")\n'
        f"component = cyl({outside / 2}, {height}, segs=96, z0=0)"
        f" | cut(cyl({bore / 2}, {3 * height}, segs=96, z0={-height}))\n"
    )
    result.update(bore_mm=bore, outside_diameter_mm=outside, width_mm=height,
                  manufacturer=row["manufacturer"], bearing_type=row["bearing_type"],
                  datum="Mounting end face Z = 0 mm, axis along +Z",
                  representation="Annular bearing mounting envelope representing d, D and total width")
    for field in ("catalogue_designation", "additional_catalogue_designations", "dimension_series"):
        if field in row:
            result[field] = row[field]
    return script, result


def mounted_insert_shapes(bearing, bore, seat_start, seat_end):
    inner_r, outer_r = bearing["inner_ring_diameter_mm"] / 2, bearing["outer_ring_diameter_mm"] / 2
    half_outer = bearing["outer_ring_width_mm"] / 2
    insert_width = bearing["inner_ring_width_mm"]
    locking_offset = bearing["locking_face_offset_mm"]
    rear_extent = insert_width - locking_offset
    axial = [i * half_outer / 12 for i in range(-12, 13)]
    crown = [(math.sqrt(outer_r**2 - y**2), y) for y in axial]
    seat = [(r + MOUNTED_INSERT_SEAT_CLEARANCE_MM, y) for r, y in crown]
    seat = [(seat[0][0], seat_start), *seat, (seat[-1][0], seat_end)]
    insert = [(inner_r, -rear_extent), (inner_r, -half_outer), *crown,
              (inner_r, half_outer), (inner_r, locking_offset)]
    return (
        f"revolve({seat},segs=96)",
        f"(revolve({insert},segs=96)"
        f" | cut(cyl({bore / 2},{4 * insert_width},segs=96,z0={-2 * insert_width})))",
    )


def pillow_block(dimensions, size):
    row, result = sourced_row(dimensions, PILLOW_BLOCK_SERIES, size)
    bearing = dimensions["insert_bearings"][row["insert_bearing"]]
    length, base_width, base_height = (row[k] for k in ("length_mm", "base_width_mm", "base_height_mm"))
    housing_width, height, shaft_height = (row[k] for k in ("housing_width_mm", "height_mm", "shaft_height_mm"))
    spacing, slot_length, slot_width = (row[k] for k in ("slot_centres_mm", "mount_slot_length_mm", "mount_slot_width_mm"))
    bore, locking_offset = row["bore_mm"], bearing["locking_face_offset_mm"]
    inner_r, outer_r = bearing["inner_ring_diameter_mm"] / 2, bearing["outer_ring_diameter_mm"] / 2
    half_outer = bearing["outer_ring_width_mm"] / 2
    insert_width = bearing["inner_ring_width_mm"]
    rear_extent = insert_width - locking_offset
    seat_gap = MOUNTED_INSERT_SEAT_CLEARANCE_MM
    crown_radius = height - shaft_height
    foot_radius = base_height / 4
    if not (0 < bore / 2 < inner_r < outer_r < min(crown_radius - seat_gap, shaft_height - seat_gap)
            and 0 < half_outer < min(rear_extent, locking_offset, housing_width / 2)
            and housing_width < base_width and 0 < slot_width <= slot_length
            and spacing + slot_length < length and slot_width < base_width):
        raise ValueError(f"{size} has incompatible housing, slot or insert dimensions")

    join_x = (spacing - slot_length) / 2 - foot_radius
    join_z = base_height / 2
    rise = shaft_height - join_z
    tangent_angle = math.acos(crown_radius / math.hypot(join_x, rise)) - math.atan2(rise, join_x)
    sweep = math.pi - 2 * tangent_angle
    shoulder = [(crown_radius * math.cos(angle), shaft_height + crown_radius * math.sin(angle))
                for angle in (tangent_angle + sweep * i / 96 for i in range(97))]
    upright = [(join_x, join_z), *shoulder, (-join_x, join_z)]
    base = rounded_rectangle(length, base_width, foot_radius)
    slot = rounded_rectangle(slot_length, slot_width, slot_width / 2)
    holes = [[(sign * spacing / 2 + x, y) for x, y in slot] for sign in (-1, 1)]

    seat, insert = mounted_insert_shapes(bearing, bore, -base_width, base_width)
    axis = f" | rot(-90,0,0) | move(0,0,{shaft_height})"
    script = (
        'units("mm")\n'
        f"housing = extrude2d({base},0,{base_height},holes={holes})"
        f" | union(extrude2d({upright},{-housing_width / 2},{housing_width / 2}) | rot(90,0,0))"
        f" | cut({seat}{axis})\n"
        f"bearing_insert = {insert}{axis}\n"
    )
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update({k: v for k, v in bearing.items() if k != "source_url"})
    result.update(
        insert_source_url=bearing["source_url"], seat_radial_clearance_mm=seat_gap,
        datum="Base mounting plane Z = 0 mm, slot centres along X, bearing axis along +Y toward the locking face",
        representation="Cast housing and sealed bearing insert fit envelopes with oblong mounting holes",
        detail="Selected casting silhouette and 0.05 mm radial seat clearance. The insert combines the ring envelopes.",
    )
    return script, result


def oval_flange_outline(half_spacing, lobe_radius, ear_radius):
    a = math.acos((lobe_radius - ear_radius) / half_spacing)
    arcs = [
        (half_spacing, ear_radius, -a, a),
        (0, lobe_radius, a, math.pi - a),
        (-half_spacing, ear_radius, math.pi - a, math.pi + a),
        (0, lobe_radius, math.pi + a, 2 * math.pi - a),
    ]
    return [(x + r * math.cos(angle), r * math.sin(angle)) for x, r, start, end in arcs
            for angle in (start + (end - start) * i / 32 for i in range(33))]


def flanged_bearing(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    bearing = dimensions["insert_bearings"][row["insert_bearing"]]
    spacing, hole_diameter = (row[k] for k in ("bolt_centres_mm", "bolt_hole_diameter_mm"))
    housing_depth, plate_depth = (row[k] for k in ("housing_depth_mm", "flange_thickness_mm"))
    recess_radius, recess_depth = row["mounting_recess_diameter_mm"] / 2, dimensions["mounting_recess_depth_mm"]
    bore, locking_face = row["bore_mm"], row["locking_face_from_mount_mm"]
    seat_axis = locking_face - bearing["locking_face_offset_mm"]
    half_outer = bearing["outer_ring_width_mm"] / 2
    outer_r = bearing["outer_ring_diameter_mm"] / 2
    inner_r = bearing["inner_ring_diameter_mm"] / 2
    hole_radius, half_spacing = hole_diameter / 2, spacing / 2
    if standard == SQUARE_FLANGED_BEARING_SERIES:
        width = row["flange_side_mm"]
        corner = (width - spacing) / 2
        flange = rounded_rectangle(width, width, corner)
        cut_centers = [(x, y, 0) for x in (-half_spacing, half_spacing) for y in (-half_spacing, half_spacing)]
        bolt_inner_r = math.sqrt(2) * half_spacing - hole_radius
        form = "square flange"
        holes = "four"
    else:
        width = row["flange_width_mm"]
        corner = (row["flange_length_mm"] - spacing) / 2
        flange = oval_flange_outline(half_spacing, width / 2, corner)
        cut_centers = [(-half_spacing, 0, 0), (half_spacing, 0, 0)]
        bolt_inner_r = half_spacing - hole_radius
        form = "oval flange"
        holes = "two"
    seat_gap = MOUNTED_INSERT_SEAT_CLEARANCE_MM
    if not (0 < hole_radius < corner and 0 < recess_depth < plate_depth < housing_depth < locking_face
            and 0 < bore / 2 < inner_r < outer_r
            and recess_depth + half_outer < seat_axis < housing_depth - half_outer
            and outer_r + seat_gap < recess_radius < bolt_inner_r):
        raise ValueError(f"{size} has incompatible housing, bolt or insert dimensions")

    hub_base_r = min(width / 2 - .25, bolt_inner_r - .5, recess_radius + plate_depth / 5)
    hub_front_r = min(hub_base_r, outer_r + plate_depth * .4)
    housing_front = [(hub_base_r, plate_depth * .75), (hub_base_r, plate_depth), (hub_front_r, housing_depth)]
    seat, insert = mounted_insert_shapes(bearing, bore, -housing_depth, housing_depth)
    axis = f" | move(0,0,{seat_axis})"
    script = (
        'units("mm")\n'
        f"housing = extrude2d({flange},0,{plate_depth})"
        f" | union(revolve({housing_front},segs=96))"
        f" | cut(cyl({hole_radius},{plate_depth+2},segs=64,z0=-1),at={cut_centers})"
        f" | cut(cyl({recess_radius},{recess_depth+1},segs=96,z0=-1))"
        f" | cut({seat}{axis})\n"
        f"bearing_insert = {insert}{axis}\n"
    )
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update({k: v for k, v in bearing.items() if k != "source_url"})
    result.update(
        insert_source_url=bearing["source_url"], seat_radial_clearance_mm=seat_gap, seat_axis_from_mount_mm=seat_axis,
        mounting_recess_depth_mm=recess_depth, datum="Mounting face Z = 0 mm, shaft on Z, locking face toward +Z",
        representation=f"Cast {form} and sealed bearing insert fit envelopes with {holes} mounting holes",
        detail="Selected casting silhouette and 0.05 mm radial seat clearance. The insert combines the ring envelopes.",
    )
    return script, result


def round_flanged_bearing(dimensions, size):
    row, result = sourced_row(dimensions, ROUND_FLANGED_BEARING_SERIES, size)
    bearing = dimensions["insert_bearings"][row["insert_bearing"]]
    flange_r, pilot_r, hole_r = (row[k] / 2 for k in ("flange_diameter_mm", "pilot_diameter_mm", "bolt_hole_diameter_mm"))
    housing_depth, plate_depth, pilot_depth = (row[k] for k in ("housing_depth_mm", "flange_thickness_mm", "pilot_depth_mm"))
    half_spacing = row["bolt_centres_mm"] / 2
    bolt_radius = math.sqrt(2) * half_spacing
    bolt_inner_r = bolt_radius - hole_r
    front_end = housing_depth - pilot_depth
    bore, locking_face = row["bore_mm"], row["locking_face_from_mount_mm"]
    seat_axis = locking_face - bearing["locking_face_offset_mm"]
    inner_r, outer_r = (bearing[k] / 2 for k in ("inner_ring_diameter_mm", "outer_ring_diameter_mm"))
    half_outer = bearing["outer_ring_width_mm"] / 2
    seat_gap = MOUNTED_INSERT_SEAT_CLEARANCE_MM
    if not (0 < hole_r and bolt_radius + hole_r < flange_r
            and 0 < bore / 2 < inner_r < outer_r < pilot_r - seat_gap < bolt_inner_r - seat_gap
            and 0 < plate_depth < front_end < locking_face
            and half_outer - pilot_depth < seat_axis < front_end - half_outer):
        raise ValueError(f"{size} has incompatible housing, pilot, bolt or insert dimensions")

    hub_base_r = min(bolt_inner_r - .5, pilot_r + plate_depth / 5)
    hub_front_r = min(hub_base_r, outer_r + plate_depth * .4)
    housing_profile = [
        (pilot_r, -pilot_depth), (pilot_r, 0), (flange_r, 0), (flange_r, plate_depth),
        (hub_base_r, plate_depth), (hub_front_r, front_end),
    ]
    seat, insert = mounted_insert_shapes(bearing, bore, -housing_depth, housing_depth)
    bolt_centres = [(x, y, 0) for x in (-half_spacing, half_spacing) for y in (-half_spacing, half_spacing)]
    axis = f" | move(0,0,{seat_axis})"
    script = (
        'units("mm")\n'
        f"housing = revolve({housing_profile},segs=96)"
        f" | cut(cyl({hole_r},{plate_depth+2},segs=64,z0=-1),at={bolt_centres})"
        f" | cut({seat}{axis})\n"
        f"bearing_insert = {insert}{axis}\n"
    )
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update({k: v for k, v in bearing.items() if k != "source_url"})
    result.update(
        insert_source_url=bearing["source_url"], seat_radial_clearance_mm=seat_gap, seat_axis_from_mount_mm=seat_axis,
        datum="Flange mounting plane Z = 0 mm, pilot to -Z, shaft axis along +Z toward the locking face",
        representation="Cast round flange and sealed bearing insert fit envelopes with four mounting holes and rear pilot",
        detail="Selected casting silhouette and 0.05 mm radial seat clearance. The insert combines the ring envelopes.",
    )
    return script, result


def wrapped_bush(dimensions, size, standard):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    bore = result.pop("diameter_mm")
    outside = positive_mm(row["outside_diameter_mm"], "Sleeve outside diameter")
    length = positive_mm(row["width_mm"], "Overall width")
    if bore >= outside:
        raise ValueError("The bore must be smaller than the sleeve outside diameter")
    radius = outside / 2
    profile = [(radius, 0), (radius, length)]
    form = row["form"]
    if form == "flanged":
        flange = positive_mm(row["flange_diameter_mm"], "Flange diameter")
        thickness = positive_mm(row["flange_thickness_mm"], "Flange thickness")
        if flange <= outside or thickness >= length:
            raise ValueError("The flange must be wider and shorter than the sleeve")
        profile = [(flange / 2, 0), (flange / 2, thickness),
                   (radius, thickness), (radius, length)]
        result.update(flange_diameter_mm=flange, flange_thickness_mm=thickness)
    elif form != "plain":
        raise ValueError(f"Unknown wrapped bush form: {form}")
    script = (
        'units("mm")\n'
        f"component = revolve({profile}, segs=96)"
        f" | cut(cyl({bore / 2}, {3 * length}, segs=96, z0={-length}))\n"
    )
    result.update(bore_mm=bore, outside_diameter_mm=outside, width_mm=length, form=form,
                  datum="Mounting end face Z = 0 mm, axis along +Z",
                  representation=f"Nominal {form} installed bush envelope with closed joint and square edges")
    return script, result


def track_roller(dimensions, size, standard):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    bore = result.pop("diameter_mm")
    outside = positive_mm(row["outside_diameter_mm"], "Maximum outside diameter")
    width = positive_mm(row["width_mm"], "Roller width")
    crown = positive_mm(row["crown_radius_mm"], "Crown radius")
    if crown <= width / 2:
        raise ValueError("The crown radius must exceed half the roller width")
    profile = []
    for step in range(25):
        axial = width * step / 24
        offset = axial - width / 2
        sag = offset ** 2 / (crown + math.sqrt(crown ** 2 - offset ** 2))
        profile.append((outside / 2 - sag, axial))
    if profile[0][0] <= bore / 2:
        raise ValueError("The crowned outer surface must clear the bore")
    script = (
        'units("mm")\n'
        f"component = revolve({profile}, segs=96)"
        f" | cut(cyl({bore / 2}, {3 * width}, segs=96, z0={-width}))\n"
    )
    result.update(bore_mm=bore, outside_diameter_mm=outside, width_mm=width,
                  crown_radius_mm=crown, datum="Mounting end face Z = 0 mm, crown at mid-width",
                  representation="Yoke-type track roller envelope with crowned running surface")
    return script, result


def linear_bush(dimensions, size, standard):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    bore = result.pop("diameter_mm")
    outside = positive_mm(row["outside_diameter_mm"], "Sleeve outside diameter")
    width = positive_mm(row["width_mm"], "Sleeve width")
    if standard == LINEAR_BUSH_SERIES and row.get("groove_count") == 0:
        if outside <= bore:
            raise ValueError("The sleeve outside diameter must exceed its bore")
        script = (
            'units("mm")\n'
            f"component = revolve({[(outside / 2, 0), (outside / 2, width)]}, segs=96)"
            f" | cut(cyl({bore / 2}, {3 * width}, segs=96, z0={-width}))\n"
        )
        result.update(bore_mm=bore, outside_diameter_mm=outside, width_mm=width,
                      groove_count=0, datum="Mounting end face Z = 0 mm, axis along +Z",
                      representation="Closed linear ball bush mounting envelope without retaining grooves")
        return script, result
    groove_diameter = positive_mm(row["groove_diameter_mm"], "Groove diameter")
    groove_width = positive_mm(row["groove_width_mm"], "Groove width")
    open_bush = standard in (OPEN_LINEAR_BUSH_SERIES, EWELLIX_OPEN_LINEAR_BUSH_SERIES)
    if standard == OPEN_LINEAR_BUSH_SERIES:
        groove_inner_span = positive_mm(row["groove_inside_span_mm"], "Inner span of grooves")
        span = groove_inner_span + 2 * groove_width
    else:
        span = positive_mm(row["groove_outside_span_mm"], "Outside span of grooves")
        groove_inner_span = span - 2 * groove_width
    if not bore < groove_diameter < outside or not 2 * groove_width < span < width:
        raise ValueError("Both grooves must fit within the sleeve and clear the bore")
    end = (width - span) / 2
    r = outside / 2
    g = groove_diameter / 2
    profile = [(r, 0), (r, end), (g, end), (g, end + groove_width),
               (r, end + groove_width), (r, width - end - groove_width),
               (g, width - end - groove_width), (g, width - end),
               (r, width - end), (r, width)]
    script = (
        'units("mm")\n'
        f"component = revolve({profile}, segs=96)"
        f" | cut(cyl({bore / 2}, {3 * width}, segs=96, z0={-width}))\n"
    )
    result.update(bore_mm=bore, outside_diameter_mm=outside, width_mm=width,
                  groove_diameter_mm=groove_diameter, groove_width_mm=groove_width,
                  groove_outside_span_mm=span, datum="Mounting end face Z = 0 mm, axis along +Z",
                  representation="Closed linear ball bush mounting envelope with two retaining grooves")
    if open_bush:
        slot = positive_mm(row["slot_width_mm"], "Minimum opening width at the nominal bore")
        angle = positive_number(row["opening_angle_deg"], "Opening angle (degrees)")
        if slot >= bore or angle >= 180:
            raise ValueError("The opening must leave a cylindrical sleeve sector")
        slope = math.tan(math.radians(angle / 2))
        half_slot = slot / 2
        # The catalogue gives the angle between the two side faces and the
        # bore chord. Fit both by locating the apex inside the bore.
        apex = math.sqrt((bore / 2) ** 2 - half_slot ** 2) - half_slot / slope
        if abs(apex) >= bore / 2:
            raise ValueError("The opening faces must meet inside the bore")
        reach = outside + 1
        limit = slope * (reach - apex)
        cutter = [(apex, 0), (reach, -limit), (reach, limit)]
        script = script.rstrip() + f" | cut(extrude2d({cutter}, -1, {width + 1}))\n"
        result.update(groove_inside_span_mm=groove_inner_span, slot_width_mm=slot, opening_angle_deg=angle,
                      catalogue_ball_rows=row["catalogue_ball_rows"],
                      datum="Mounting end face Z = 0 mm, opening along +X",
                      representation="Open linear ball bearing mounting envelope with two retaining grooves")
        if standard == EWELLIX_OPEN_LINEAR_BUSH_SERIES and "groove_diameter_source_url" in row:
            result["groove_diameter_source_url"] = row["groove_diameter_source_url"]
    return script, result


def spherical_plain_bearing(dimensions, size, standard, tilt=0):
    row, result = sourced_row(dimensions, standard, size)
    inner, outer, segments = spherical_ring_profiles(row, result, tilt)
    result.update(datum="Common spherical centre at the origin, outer ring axis along Z",
                  representation="Two separate spherical plain bearing rings with nominal spherical interfaces")
    return (
        'units("mm")\n'
        f"outer_ring = revolve({outer}, segs={segments})\n"
        f"inner_ring = revolve({inner}, segs={segments}) | rot(0,{tilt},0)\n"
    ), result


def spherical_ring_profiles(row, result, tilt):
    bore = positive_mm(row["bore_mm"], "Bearing bore") / 2
    outside = positive_mm(row["outside_diameter_mm"], "Bearing outside diameter") / 2
    inner_half = positive_mm(row["inner_width_mm"], "Inner ring width") / 2
    outer_half = positive_mm(row["outer_width_mm"], "Outer ring width") / 2
    race = positive_mm(row["raceway_diameter_mm"], "Spherical raceway diameter") / 2
    tilt_limit = positive_number(row["tilt_limit_deg"], "Catalogue tilt limit (degrees)")
    if not math.isfinite(tilt) or abs(tilt) > tilt_limit:
        raise ValueError(f"Tilt must stay within ±{tilt_limit:g} degrees")
    clearance = SPHERICAL_RADIAL_CLEARANCE_MM
    if not outer_half < inner_half < race:
        raise ValueError("The spherical raceway must fit the ring diameters and widths")
    if math.hypot(bore, inner_half) >= race:
        raise ValueError("The inner spherical ring must clear the bore at both faces")

    # Sculta caps a revolution at 128 segments. Bound the chord error of
    # the outer race using its widest latitude interval and one azimuth step.
    half_angle = 2 * math.asin(math.sqrt(clearance / (4 * (race + clearance))))
    segments = min(128, max(96, 4 * math.ceil(math.pi / (4 * half_angle))))
    lat_step = math.asin(outer_half / race) - math.asin(outer_half * 31 / (32 * race))
    projection = math.cos(math.pi / segments) * math.cos(lat_step / 2)
    clearance = max(clearance, (race + clearance / 4) / projection - race)
    if race + clearance >= outside:
        raise ValueError("The spherical raceway must fit the ring diameters and widths")

    def race_points(radius, half_width):
        axial = [half_width * i / 32 for i in range(-32, 33)]
        return [(math.sqrt(radius ** 2 - z ** 2), z) for z in axial]

    inner = [(bore, -inner_half), *race_points(race, inner_half), (bore, inner_half), (bore, -inner_half)]
    outer = [(outside, -outer_half), (outside, outer_half),
             *reversed(race_points(race + clearance, outer_half)), (outside, -outer_half)]
    result.update(bore_mm=2 * bore, outside_diameter_mm=2 * outside, inner_width_mm=2 * inner_half,
                  outer_width_mm=2 * outer_half, raceway_diameter_mm=2 * race, tilt_deg=tilt,
                  catalogue_tilt_limit_deg=tilt_limit, cad_radial_clearance_mm=clearance,
                  material=row["material"])
    return inner, outer, segments


def rod_end(dimensions, size, standard, tilt):
    row, result = sourced_row(dimensions, standard, size)
    inner, eye, segments = spherical_ring_profiles(row, result, tilt)
    height = positive_mm(row["centre_height_mm"], "End face to eye centre")
    shoulder = positive_mm(row["shoulder_distance_mm"], "Eye centre to shank shoulder")
    thread = positive_mm(row["thread_diameter_mm"], "Thread nominal diameter")
    female = standard == FEMALE_ROD_END_SERIES
    shank = positive_mm(row["shank_diameter_mm"], "Shank diameter") / 2 if female else thread / 2
    pitch = positive_mm(row["thread_pitch_mm"], "Thread pitch")
    thread_length = positive_mm(row["thread_length_mm"], "Thread length")
    head = result["outside_diameter_mm"] / 2
    eye_half = result["outer_width_mm"] / 2
    race = result["raceway_diameter_mm"] / 2
    start = max(race + result["cad_radial_clearance_mm"] + 1, 0.65 * head)
    if not start < min(shoulder, head) or shank >= head or not shoulder < height - thread_length:
        raise ValueError("The transition and thread must fit between the eye and the shank end")
    neck = min(shank, math.sqrt(head ** 2 - start ** 2) * 0.7)
    stations = [(start, neck, eye_half), (shoulder, shank, shank)]
    if female:
        flats = positive_mm(row["wrench_flats_mm"], "Wrench size")
        flats_length = positive_mm(row["wrench_length_mm"], "Wrench flat length")
        if not thread < flats < 2 * shank or flats_length >= thread_length:
            raise ValueError("Both wrench flats must fit within the internally threaded shank")
        # A continuous loft avoids sliver faces where the shank met the transition.
        stations.append((height, shank, shank))
        minor = positive_mm(thread - 5 * math.sqrt(3) * pitch / 8, "Internal thread minor diameter")
        shank_union = ""
        bore = f"cyl({minor / 2}, {thread_length + 1}, segs=64, z0=0) | rot(-90,0,0) | move(0,{-height - 1},0)"
        stop = -height + (flats_length - 1) / 2
        cuts = f" | cut({bore})" + "".join(
            f" | cut(box({2 * shank + 2}, {flats_length + 1}, {shank + 1}, z0={z}) | move(0,{stop},0))"
            for z in (flats / 2, -flats / 2 - shank - 1)
        )
        result.update(thread_minor_diameter_mm=minor, wrench_flats_mm=flats, wrench_length_mm=flats_length)
        attachment = "Female rod end with simplified housing transition, blind thread envelope and separate inner ring"
    else:
        pitch_diameter = positive_mm(thread - 3 * math.sqrt(3) * pitch / 8, "External thread pitch diameter")
        plain_end = height - thread_length
        overlap = min((height - shoulder) / 4, (shoulder - start) / 4)
        profile = [(shank, shoulder - overlap), (shank, plain_end),
                   (pitch_diameter / 2, plain_end), (pitch_diameter / 2, height)]
        shank_union = f" | union(revolve({profile}, segs=64) | rot(90,0,0))"
        cuts = ""
        result.update(thread_pitch_diameter_mm=pitch_diameter)
        attachment = "Male rod end with simplified housing transition, smooth external thread envelope and separate inner ring"
    sections = [
        (z, [(a * math.cos(math.tau * i / 64), b * math.sin(math.tau * i / 64)) for i in range(64)])
        for z, a, b in stations
    ]
    result.update(centre_height_mm=height, shoulder_distance_mm=shoulder, shank_diameter_mm=2 * shank,
                  thread_diameter_mm=thread, thread_pitch_mm=pitch, thread_length_mm=thread_length,
                  datum="Eye centre at the origin, head axis along Z and shank along −Y",
                  representation=attachment)
    if "thread_hand" in row:
        result["thread_hand"] = row["thread_hand"]
    return (
        'units("mm")\n'
        f"housing = revolve({eye}, segs={segments}) | union(loft({sections}, segs=64) | rot(90,0,0))"
        f"{shank_union}{cuts}\n"
        f"inner_ring = revolve({inner}, segs={segments}) | rot(0,{tilt},0)\n"
    ), result


def flanged_linear_bush(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    bore = positive_mm(row["bore_mm"], "Working bore") / 2
    sleeve = positive_mm(row["sleeve_diameter_mm"], "Sleeve diameter") / 2
    flange = positive_mm(row["flange_diameter_mm"], "Flange diameter") / 2
    length = positive_mm(row["length_mm"], "Overall length")
    height = positive_mm(row["flange_thickness_mm"], "Flange thickness")
    pitch = positive_mm(row["bolt_circle_mm"], "Bolt circle diameter") / 2
    hole = positive_mm(row["hole_diameter_mm"], "Mounting clearance bore") / 2
    recess = positive_mm(row["counterbore_mm"], "Counterbore diameter") / 2
    depth = positive_mm(row["counterbore_depth_mm"], "Counterbore depth")
    if not bore < sleeve < pitch - recess < pitch + recess < flange:
        raise ValueError("The flange holes must clear the sleeve and fit inside the flange")
    if not hole < recess or not depth < height < length:
        raise ValueError("Each counterbore must bottom inside the flange above its through-hole")
    profile = [(bore, 0), (flange, 0), (flange, height), (sleeve, height),
               (sleeve, length), (bore, length), (bore, 0)]
    centers = [(pitch, 0), (0, pitch), (-pitch, 0), (0, -pitch)]
    tool = [(recess, -1), (recess, depth), (hole, depth), (hole, height + 1)]
    cuts = "".join(f" | cut(revolve({tool}, segs=48) | move({x},{y},0))" for x, y in centers)
    result.update(bore_mm=2 * bore, sleeve_diameter_mm=2 * sleeve, flange_diameter_mm=2 * flange,
                  length_mm=length, flange_thickness_mm=height, bolt_circle_mm=2 * pitch,
                  hole_diameter_mm=2 * hole, counterbore_mm=2 * recess, counterbore_depth_mm=depth,
                  datum="Counterbored flange face Z = 0 mm, sleeve extends along +Z",
                  representation="Round-flange linear ball bushing mounting envelope with four counterbored holes")
    return f'units("mm")\ncomponent = revolve({profile}, segs=96){cuts}\n', result


def shaft_collar(dimensions, size, standard, tip_clearance):
    row, result = sourced_row(dimensions, standard, size)
    bore = positive_mm(row["bore_mm"], "Shaft bore") / 2
    outside = positive_mm(row["outside_diameter_mm"], "Collar outside diameter") / 2
    width = positive_mm(row["width_mm"], "Collar width")
    edge = positive_mm(row["cad_chamfer_mm"], "Selected collar chamfer")
    screw_d = positive_mm(row["screw_diameter_mm"], "Set screw diameter")
    pitch = positive_mm(row["screw_pitch_mm"], "Set screw pitch")
    length = positive_mm(row["screw_length_mm"], "Set screw length")
    slot_width = positive_mm(row["slot_width_mm"], "Slot width")
    slot_depth = positive_mm(row["slot_depth_mm"], "Slot depth")
    point = positive_mm(row["point_diameter_mm"], "Point diameter") / 2
    screw = positive_mm(screw_d - 3 * math.sqrt(3) * pitch / 8, "Set screw pitch diameter") / 2
    hole = screw + 0.02
    if not math.isfinite(tip_clearance) or not 0 <= tip_clearance < outside - bore - pitch:
        raise ValueError("The screw tip must clear the shaft while leaving room for thread engagement")
    if not point < screw < width / 2 or not hole < width / 2 - edge or bore >= outside - edge:
        raise ValueError("The chamfer and screw hole must fit inside the collar wall")
    cone_length = screw - point
    if slot_width >= 2 * screw or slot_depth + cone_length >= length:
        raise ValueError("The slot and conical point must leave a cylindrical thread region")

    rim = [(bore,0), (outside,0), (outside,width-edge), (outside-edge,width),
           (bore,width), (bore,0)]
    screw_profile = [(screw,0), (screw,length-cone_length), (point,length)]
    tip_x = bore + tip_clearance
    result.update(bore_mm=2 * bore, outside_diameter_mm=2 * outside, width_mm=width, screw_diameter_mm=screw_d,
                  screw_length_mm=length, screw_pitch_mm=pitch, threaded_hole_mm=2 * hole, slot_width_mm=slot_width,
                  slot_depth_mm=slot_depth, point_diameter_mm=2 * point, tip_clearance_mm=tip_clearance,
                  datum="Collar bore along Z, screw enters the collar along −X at mid-width",
                  representation="Solid shaft collar with a separate slotted cone-point set screw and smooth thread envelopes")
    return (
        'units("mm")\n'
        f"collar = revolve({rim}, segs=96)"
        f" | cut(cyl({hole}, {outside + 1}, segs=64, z0=0) | rot(0,90,0) | move(0,0,{width / 2}))\n"
        f"adjusting_screw = revolve({screw_profile}, segs=64)"
        f" | cut(box({2 * screw + 2}, {slot_width}, {slot_depth + 0.5}, z0=-0.5))"
        f" | rot(0,-90,0) | move({tip_x + length},0,{width / 2})\n"
    ), result


def clamp_collar(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    split = standard == SPLIT_CLAMP_COLLAR_SERIES
    bore = positive_mm(row["bore_mm"], "Shaft bore") / 2
    outside = positive_mm(row["outside_diameter_mm"], "Collar outside diameter") / 2
    width = positive_mm(row["width_mm"], "Collar width")
    slot = positive_mm(row["slot_width_mm"], "Clamping slot height")
    protrusion = float(row["max_head_protrusion_mm"])
    screw_d = positive_mm(row["screw_diameter_mm"], "Clamp screw diameter")
    pitch = positive_mm(row["screw_pitch_mm"], "Clamp screw pitch")
    length = positive_mm(row["cad_screw_length_mm"], "Selected screw length")
    head = positive_mm(row["screw_head_diameter_mm"], "Screw head diameter") / 2
    height = positive_mm(row["screw_head_height_mm"], "Screw head height")
    socket = positive_mm(row["socket_flats_mm"], "Hex socket width across flats")
    socket_depth = positive_mm(row["socket_depth_mm"], "Hex socket depth")
    hole_type = row["threaded_hole"]
    if hole_type not in ("through", "blind"):
        raise ValueError("The clamp screw hole must be through or blind")
    if not math.isfinite(protrusion) or protrusion < 0:
        raise ValueError("Maximum screw protrusion must be finite and nonnegative")
    if not 0 < socket / math.sqrt(3) < head or not socket_depth < height:
        raise ValueError("The hex socket must fit inside the screw head")

    screw = positive_mm(screw_d - 3 * math.sqrt(3) * pitch / 8, "Screw pitch diameter") / 2
    thread_hole = screw + 0.02
    clearance = screw_d / 2 + 0.2
    counterbore = head + 0.08
    offset = (outside + bore) / 2
    if not thread_hole < clearance < counterbore < width / 2:
        raise ValueError("The coaxial screw bores must fit within the collar width")
    if not bore + clearance < offset or slot / 2 >= outside - offset:
        raise ValueError("The screw passage and the clamping slot must fit within the collar")
    if offset + counterbore >= outside + protrusion:
        raise ValueError("The clamp wall is too narrow to seat the screw head")
    seat = math.sqrt((outside + protrusion) ** 2 - (offset + counterbore) ** 2) - height - 0.15
    lower_lip = seat + slot / 2
    depth = length + 0.6 if hole_type == "blind" else seat + outside + 1
    if not seat > slot / 2 or not length > lower_lip + pitch:
        raise ValueError("The screw must seat above the slot and engage the opposite lip")
    if math.hypot(offset + screw, length - seat) >= outside:
        raise ValueError("The screw tip must stay inside the collar outside diameter")
    if hole_type == "blind" and math.hypot(offset + thread_hole, depth - seat) >= outside - 0.2:
        raise ValueError("The blind hole bottom must stay inside the collar wall")

    rim = [(bore, 0), (outside, 0), (outside, width), (bore, width), (bore, 0)]
    half_slot = slot / 2
    axes = [
        f" | rot(90,0,0) | move({x},{seat},{width / 2})"
        for x in ((-offset, offset) if split else (-offset,))
    ]
    result.update(bore_mm=2 * bore, outside_diameter_mm=2 * outside, width_mm=width, slot_width_mm=slot,
                  max_head_protrusion_mm=protrusion, screw_diameter_mm=screw_d, screw_pitch_mm=pitch,
                  screw_length_mm=length, screw_head_diameter_mm=2 * head, screw_head_height_mm=height,
                  socket_flats_mm=socket, socket_depth_mm=socket_depth, threaded_hole=hole_type,
                  screw_seat_y_mm=seat, screw_axis_offset_mm=offset, threaded_hole_depth_from_seat_mm=depth,
                  threaded_hole_diameter_mm=2 * thread_hole)
    body = f"revolve({rim}, segs=96)"
    head_cuts = "".join(
        f" | cut(cyl({counterbore}, {outside + 1}, segs=32, z0={-outside - 1}){axis})"
        f" | cut(cyl({clearance}, {seat + 1}, segs=32, z0=-1){axis})" for axis in axes
    )
    thread_cuts = "".join(
        f" | cut(cyl({thread_hole}, {depth - seat}, segs=32, z0={seat}){axis})" for axis in axes
    )
    screw_shape = (
        f"revolve({[(head, -height), (head, 0), (screw, 0), (screw, length)]}, segs=32)"
        f" | cut(cyl({socket / math.sqrt(3)}, {socket_depth + 0.5}, segs=6, z0={-height - 0.5}))"
    )
    if split:
        mask_width = outside - half_slot + 1
        mask = f"box({2 * outside + 2}, {mask_width}, {width + 2}, z0=-1)"
        mask_offset = half_slot + mask_width / 2
        result.update(datum="Bore along Z, halves split across Y = 0, screws enter along −Y at mid-width",
                      representation="Two-piece clamp collar with two hex socket screws and smooth thread envelopes")
        script = (
            f"upper_half = {body} | intersect({mask} | move(0,{mask_offset},0)){head_cuts}\n"
            f"lower_half = {body} | intersect({mask} | move(0,{-mask_offset},0)){thread_cuts}\n"
            f"left_screw = {screw_shape}{axes[0]}\n"
            f"right_screw = {screw_shape}{axes[1]}\n"
        )
    else:
        slot_profile = [(-outside - 1, -half_slot), (offset, -half_slot)]
        for step in range(1, 24):
            angle = math.pi * (step / 24 - 0.5)
            slot_profile.append((offset + half_slot * math.cos(angle), half_slot * math.sin(angle)))
        slot_profile.extend(((offset, half_slot), (-outside - 1, half_slot)))
        result.update(datum="Bore along Z, open slot toward −X, screw enters along −Y at mid-width",
                      representation="One-piece clamp collar with a separate hex socket screw and smooth thread envelopes")
        script = (
            f"collar = {body} | cut(extrude2d({slot_profile}, -1, {width + 1})){head_cuts}{thread_cuts}\n"
            f"clamping_screw = {screw_shape}{axes[0]}\n"
        )
    return 'units("mm")\n' + script, result


def guide_rail(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    width = positive_mm(row["width_mm"], "Rail width")
    height = positive_mm(row["height_mm"], "Rail height")
    bore = positive_mm(row["bore_mm"], "Mounting clearance diameter")
    counterbore = positive_mm(row["counterbore_mm"], "Counterbore diameter")
    depth = positive_mm(row["counterbore_depth_mm"], "Counterbore depth")
    pitch = positive_mm(row["pitch_mm"], "Hole pitch")
    min_end = positive_mm(row["min_end_mm"], "Minimum end distance")
    max_end = positive_mm(row["max_end_mm"], "Maximum end distance")
    minimum = positive_mm(row["min_length_mm"], "Minimum rail length")
    standard_maximum = positive_mm(row["max_symmetric_length_mm"], "Maximum symmetric rail length")
    request_only_maximum = row.get("request_only_max_symmetric_length_mm")
    maximum = (positive_mm(request_only_maximum, "Maximum request-only rail length")
               if request_only_maximum is not None else standard_maximum)
    if maximum < standard_maximum:
        raise ValueError("The request-only maximum must be at least the standard maximum")
    if not bore < counterbore < width or depth >= height or pitch <= counterbore:
        raise ValueError("The mounting holes and counterbores must fit the rail")
    if not counterbore / 2 < min_end <= max_end or not minimum <= length <= maximum:
        raise ValueError("Length or end distances are outside the symmetric rail range")
    intervals = math.floor((length - 2 * min_end) / pitch)
    end = (length - intervals * pitch) / 2
    if intervals < 0 or end > max_end:
        raise ValueError("Length does not admit a symmetric mounting pattern")
    positions = [end + i * pitch for i in range(intervals + 1)]
    script = f'units("mm")\ncomponent = box({length}, {width}, {height}, z0=0) | move({length / 2},0,0)'
    for x in positions:
        script += (
            f" | cut(cyl({bore / 2}, {height + 2}, segs=48, z0=-1) | move({x},0,0))"
            f" | cut(cyl({counterbore / 2}, {depth + 1}, segs=48, z0={height - depth}) | move({x},0,0))"
        )
    result.update(length_mm=length, width_mm=width, height_mm=height, bore_mm=bore,
                  counterbore_mm=counterbore, counterbore_depth_mm=depth, pitch_mm=pitch,
                  end_distance_mm=end, mounting_positions_mm=positions,
                  datum="Rail mounting plane Z = 0 mm, left end X = 0 mm",
                  representation="Guide rail installation envelope with a symmetric counterbored mounting pattern")
    if request_only_maximum is not None:
        result["request_only_length"] = length > standard_maximum
    for field in ("mounting_bolt", "catalogue_mass_kg_per_m"):
        if field in row:
            result[field] = row[field]
    return script + "\n", result


def guide_block(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    width = positive_mm(row["width_mm"], "Block width")
    length = positive_mm(row["length_mm"], "Block length")
    height = positive_mm(row["height_mm"], "Installed height")
    clearance = positive_mm(row["underside_height_mm"], "Underside height")
    rail_width = positive_mm(row["rail_width_mm"], "Rail envelope width")
    rail_height = positive_mm(row["rail_height_mm"], "Rail envelope height")
    along = positive_mm(row["along_pitch_mm"], "Mounting pitch along travel")
    across = positive_mm(row["across_pitch_mm"], "Mounting pitch across travel")
    hole = positive_mm(row["hole_core_mm"], "Mounting thread core diameter")
    half_wall = (width - across) / 2
    if not clearance < rail_height < height or not rail_width + hole < across < width - hole:
        raise ValueError("The rail channel and mounting holes must fit across the block")
    if not hole < along < length - hole:
        raise ValueError("The mounting holes must fit along the block")
    wall = positive_mm(row.get("mounting_edge_mm", half_wall), "Mounting row edge offset")
    if not math.isclose(wall, half_wall, abs_tol=0.01):
        raise ValueError("The block requires symmetric mounting rows")
    script = (
        'units("mm")\n'
        f"component = box({length}, {width}, {height - clearance}, z0={clearance})"
        f" | cut(box({length + 2}, {rail_width}, {rail_height + 1}, z0=-1))"
    )
    for x in (-along / 2, along / 2):
        for y in (-across / 2, across / 2):
            script += f" | cut(cyl({hole / 2}, {height + 2}, segs=48, z0=-1) | move({x},{y},0))"
    result.update(length_mm=length, width_mm=width, height_mm=height, underside_height_mm=clearance,
                  rail_width_mm=rail_width, rail_height_mm=rail_height,
                  along_pitch_mm=along, across_pitch_mm=across, hole_core_mm=hole,
                  mounting_thread=row["mounting_thread"],
                  datum="Rail mounting plane Z = 0 mm, block centered in X and Y",
                  representation="Guide block installation envelope with rail channel and smooth mounting cores")
    return script + "\n", result


def steel_bar(dimensions, size, length, standard, *, corner_radius=None):
    if standard == ROUND_BAR_STANDARD and "extended_diameters" in dimensions:
        diameter = positive_mm(float(size), "Bar diameter")
        size = str(int(diameter)) if diameter.is_integer() else str(diameter)
        rule = dimensions["extended_diameters"]
        if diameter > rule["above_mm"] and size not in dimensions["sizes"]:
            row = {**rule["row"], "diameter_mm": diameter}
            dimensions = {**dimensions, "sizes": {size: row}}
    row, result = sourced_row(dimensions, standard, size)
    rounded_bar = standard in (SQUARE_BAR_STANDARD, HEX_BAR_STANDARD) and "max_corner_radius_mm" in row
    if corner_radius is not None and not rounded_bar:
        raise ValueError("A corner radius requires a square or hexagonal bar recipe with a verified radius limit")
    radius = positive_mm(corner_radius, "Corner radius") if corner_radius else 0
    if rounded_bar:
        limit = positive_mm(row["max_corner_radius_mm"], "Maximum corner radius")
        if radius > limit:
            raise ValueError(f"{size} permits a corner radius from 0 to {limit:g} mm")
        result.update(corner_radius_mm=radius, max_corner_radius_mm=limit,
                      size_deviation_mm=row["size_deviation_mm"],
                      reference_section_area_mm2=row["reference_section_area_mm2"],
                      reference_mass_kg_per_m=row["reference_mass_kg_per_m"])
    if standard == ROUND_BAR_STANDARD:
        diameter = positive_mm(row["diameter_mm"], "Bar diameter")
        shape = f"cyl({diameter / 2}, {length}, segs=96, z0=0)"
        result.update(diameter_mm=diameter, nominal_area_mm2=math.pi * diameter ** 2 / 4)
        for field in ("diameter_deviation_mm", "reference_section_area_mm2", "reference_mass_kg_per_m"):
            if field in row:
                result[field] = row[field]
        section = "Round"
    elif standard == HEX_BAR_STANDARD:
        flats = positive_mm(row["across_flats_mm"], "Bar width across flats")
        corner = flats / math.sqrt(3)
        shape = f"cyl({corner}, {length}, segs=6, z0=0)"
        if radius:
            vertices = [(corner * math.cos(angle), corner * math.sin(angle))
                        for angle in (step * math.pi / 3 for step in range(6))]
            profile = filleted_outline(vertices, [radius] * 6)
            shape = f"extrude2d({profile}, 0, {length})"
        result.update(across_flats_mm=flats, nominal_area_mm2=math.sqrt(3) * flats ** 2 / 2)
        section = "Hexagonal"
    else:
        width = positive_mm(row["width_mm"], "Bar width")
        is_square = standard == SQUARE_BAR_STANDARD
        depth = width if is_square else positive_mm(row["thickness_mm"], "Flat bar thickness")
        if depth > width:
            raise ValueError("Flat bar thickness cannot exceed the width")
        shape = f"box({width}, {depth}, {length}, z0=0)"
        result.update(width_mm=width, thickness_mm=depth, nominal_area_mm2=width * depth)
        if radius:
            if 2 * radius >= width:
                raise ValueError("Both corners must fit within the bar width")
            profile = rounded_rectangle(width, depth, radius)
            shape = f"extrude2d({profile}, 0, {length})"
        section = "Square" if is_square else "Flat"
        if standard == FLAT_BAR_STANDARD and "form" in row:
            result.update(form=row["form"], width_deviation_mm=row["width_deviation_mm"],
                          thickness_deviation_mm=row["thickness_deviation_mm"],
                          theoretical_mass_kg_per_m=width * depth * 0.00785)
    result.update(length_mm=length, datum="Section centered in X and Y, cut end at Z = 0 mm",
                  representation=f"{section} hot-rolled steel bar with nominal section and square cut ends")
    return f'units("mm")\ncomponent = {shape}\n', result


def rounded_rectangle(width, height, radius):
    x = width / 2 - radius
    y = height / 2 - radius
    corners = ((x, y), (-x, y), (-x, -y), (x, -y))
    outline = [
        (cx + radius * math.cos(angle), cy + radius * math.sin(angle))
        for quadrant, (cx, cy) in enumerate(corners)
        for angle in (math.pi / 2 * (quadrant + step / 16) for step in range(17))
    ]
    if radius * 2 == min(width, height):
        # Adjacent arcs share an endpoint when a straight side vanishes.
        return [point for index, point in enumerate(outline)
                if math.dist(point, outline[index - 1]) > 1e-10]
    return outline


def ellipse_outline(width, depth, segments=128):
    angles = (2 * math.pi * step / segments for step in range(segments))
    return [(width / 2 * math.cos(angle), depth / 2 * math.sin(angle)) for angle in angles]


def aluminium_bar(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    if "diameter_mm" in row:
        diameter = positive_mm(row["diameter_mm"], "Bar diameter")
        shape = f"cyl({diameter / 2}, {length}, segs=96, z0=0)"
        area = math.pi * diameter ** 2 / 4
        section = "Round"
        result.update(diameter_mm=diameter)
    else:
        width = positive_mm(row["width_mm"], "Bar width")
        thickness = positive_mm(row["thickness_mm"], "Bar thickness")
        radius = positive_mm(row["corner_radius_mm"], "Corner radius") if row["corner_radius_mm"] != 0 else 0
        if width < thickness or 2 * radius > thickness:
            raise ValueError("The corner radius and thickness must fit within the bar section")
        profile = rounded_rectangle(width, thickness, radius) if radius else (
            [(-width / 2, -thickness / 2), (width / 2, -thickness / 2),
             (width / 2, thickness / 2), (-width / 2, thickness / 2)]
        )
        shape = f"extrude2d({profile}, 0, {length})"
        area = width * thickness - (4 - math.pi) * radius ** 2
        section = "Square" if width == thickness else "Rectangular"
        result.update(width_mm=width, thickness_mm=thickness, corner_radius_mm=radius)
    result.update(length_mm=length, nominal_area_mm2=area,
                  datum="Section centered in X and Y, cut end at Z = 0 mm",
                  representation=f"{section} extruded aluminium bar with square cut ends")
    return f'units("mm")\ncomponent = {shape}\n', result


def stock_tube(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    wall = positive_mm(row["wall_mm"], "Nominal wall")
    form = row["form"]
    cold_formed = standard == COLD_FORMED_TUBE_STANDARD
    steel = standard == STEEL_TUBE_STANDARD or cold_formed
    if form == "CHS":
        diameter = positive_mm(row["diameter_mm"], "Tube outside diameter")
        bore = diameter - 2 * wall
        if bore <= 0:
            raise ValueError("The tube wall must leave an open bore")
        area = math.pi / 4 * (diameter ** 2 - bore ** 2)
        outer_section = ellipse_outline(diameter, diameter)
        inner_section = ellipse_outline(bore, bore)
        result.update(diameter_mm=diameter, bore_mm=bore)
    elif form in ("SHS", "RHS"):
        width = positive_mm(row["width_mm"], "Tube section width")
        depth = positive_mm(row["depth_mm"], "Tube section depth")
        if (form == "SHS") != (width == depth):
            raise ValueError("SHS needs equal sides and RHS needs unequal sides")
        inner_width, inner_depth = width - 2 * wall, depth - 2 * wall
        if min(inner_width, inner_depth) <= 0:
            raise ValueError("The tube wall must leave an open bore")
        if steel:
            if cold_formed:
                # EN 10219-2 Annex A.3 uses different radii in three thickness bands.
                factor = 2 if wall <= 6 else 2.5 if wall <= 10 else 3
                outer_radius, calculation_radius = factor * wall, (factor - 1) * wall
            else:
                outer_radius, calculation_radius = 1.5 * wall, wall
            # A thick-wall section can have a bore too narrow for the calculation radius.
            inner_radius = min(calculation_radius, min(inner_width, inner_depth) / 2)
        else:
            outer_radius = positive_mm(row["outer_radius_mm"], "Outer corner radius")
            inner_radius = positive_mm(row["inner_radius_mm"], "Inner corner radius")
            if 2 * inner_radius >= min(inner_width, inner_depth):
                raise ValueError("The nominal inner radius must fit within the bore")
        if 2 * outer_radius >= min(width, depth):
            raise ValueError("The wall and nominal radii must fit with room for an open bore")
        if outer_radius >= inner_radius + (2 + math.sqrt(2)) * wall:
            raise ValueError("The outer corner must contain the inner corner")
        outer_section = rounded_rectangle(width, depth, outer_radius)
        inner_section = rounded_rectangle(inner_width, inner_depth, inner_radius)
        area = width * depth - inner_width * inner_depth
        area -= (4 - math.pi) * (outer_radius ** 2 - inner_radius ** 2)
        result.update(width_mm=width, depth_mm=depth, outer_radius_mm=outer_radius,
                      inner_radius_mm=inner_radius)
        if steel and inner_radius < calculation_radius:
            result.update(calculation_inner_radius_mm=calculation_radius,
                          calculation_area_mm2=area + (4 - math.pi) * (calculation_radius ** 2 - inner_radius ** 2))
    elif form == "EHS" and steel:
        width = positive_mm(row["width_mm"], "Tube major axis")
        depth = positive_mm(row["depth_mm"], "Tube minor axis")
        if not width > depth > 2 * wall:
            raise ValueError("An elliptical tube requires distinct axes and room for an open bore")
        inner_width, inner_depth = width - 2 * wall, depth - 2 * wall
        outer_section = ellipse_outline(width, depth)
        inner_section = ellipse_outline(inner_width, inner_depth)
        area = math.pi / 4 * (width * depth - inner_width * inner_depth)
        result.update(width_mm=width, depth_mm=depth, bore_width_mm=inner_width, bore_depth_mm=inner_depth,
                      section_definition=f"{standard} Annex A.4 nested ellipses with the major axis along X")
    else:
        raise ValueError(f"Unknown stock tube form: {form}")
    holes = [inner_section]
    if "centre_web_mm" in row:
        if form != "RHS":
            raise ValueError("A centre web requires a rectangular tube")
        centre_web = positive_mm(row["centre_web_mm"], "Centre web thickness")
        cell_width = (inner_width - centre_web) / 2
        if cell_width <= 2 * inner_radius:
            raise ValueError("The centre web must leave two open cells with room for their radii")
        cell = rounded_rectangle(cell_width, inner_depth, inner_radius)
        offset = (cell_width + centre_web) / 2
        holes = [[(x + side * offset, y) for x, y in cell] for side in (-1, 1)]
        area += centre_web * inner_depth + (4 - math.pi) * inner_radius ** 2
        result.update(centre_web_mm=centre_web, bore_count=2, centre_web_source_url=row["centre_web_source_url"])
    material = "Hot-finished steel" if steel else "Extruded aluminium"
    if cold_formed:
        material = "Cold-formed welded steel"
    result.update(length_mm=length, wall_mm=wall, form=form, nominal_area_mm2=area,
                  datum="Section centered in X and Y, cut end at Z = 0 mm",
                  representation=f"{material} {form} nominal section with open bore and square cut ends")
    script = f"extrude2d({outer_section}, 0, {length}, holes={holes})"
    return f'units("mm")\ncomponent = {script}\n', result


def filleted_outline(vertices, radii, *, steps=16):
    profile, setbacks = [], []
    for i, ((x, y), radius) in enumerate(zip(vertices, radii, strict=True)):
        if radius == 0:
            profile.append((x, y))
            setbacks.append(0)
            continue
        px, py = vertices[i - 1]
        nx, ny = vertices[(i + 1) % len(vertices)]
        previous = math.hypot(px - x, py - y)
        following = math.hypot(nx - x, ny - y)
        ax, ay = (px - x) / previous, (py - y) / previous
        bx, by = (nx - x) / following, (ny - y) / following
        turn = math.atan2(ay * bx - ax * by, -ax * bx - ay * by)
        if not 0 < abs(turn) < math.pi:
            raise ValueError("A fillet requires two adjoining non-collinear edges")
        inset = radius * math.tan(abs(turn) / 2)
        scale = radius / math.sin(abs(turn))
        cx, cy = x + (ax + bx) * scale, y + (ay + by) * scale
        start = math.atan2(y + inset * ay - cy, x + inset * ax - cx)
        for step in range(steps+1):
            angle = start + turn * step / steps
            profile.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
        setbacks.append(inset)
    for i, point in enumerate(vertices):
        if setbacks[i - 1] + setbacks[i] >= math.dist(vertices[i - 1], point):
            raise ValueError("Adjacent fillet tangencies must leave room on the profile edge")
    return profile


def formed_strip_outline(centerline, thickness, inside_radii):
    half_wall = thickness / 2
    normals = []
    for (x0, y0), (x1, y1) in zip(centerline, centerline[1:]):
        length = math.hypot(x1-x0, y1-y0)
        normals.append(((y0-y1)/length, (x1-x0)/length))
    left, right, left_radii, right_radii = [], [], [], []
    for (x, y), before, after, radius in zip(centerline, [normals[0], *normals],
                                             [*normals, normals[-1]], inside_radii, strict=True):
        scale = half_wall / (1 + before[0]*after[0] + before[1]*after[1])
        dx, dy = scale*(before[0]+after[0]), scale*(before[1]+after[1])
        left.append((x+dx, y+dy))
        right.append((x-dx, y-dy))
        turn = before[0]*after[1] - before[1]*after[0]
        if radius is None:
            left_radii.append(0)
            right_radii.append(0)
        else:
            left_radii.append(radius + thickness if turn < 0 else radius)
            right_radii.append(radius + thickness if turn > 0 else radius)
    return filleted_outline(left + right[::-1], left_radii + right_radii[::-1])


def drywall_web(width, thickness, rib_offset, rib_width, rib_height):
    xlo, xhi = -width/2 + thickness/2, width/2 - thickness/2
    baseline = thickness/2
    ramp = rib_height
    start = -width/2 + rib_offset
    near = [(start, baseline), (start+ramp, baseline+rib_height),
            (start+rib_width-ramp, baseline+rib_height), (start+rib_width, baseline)]
    return [(xlo, baseline), *near, *((-x, y) for x, y in reversed(near)), (xhi, baseline)]


def drywall_profile(dimensions, size, length, thickness, standard):
    row, result = sourced_row(dimensions, standard, size)
    stud = standard == DRYWALL_STUD_SERIES
    length = positive_mm(length, "Stud cut length" if stud else "Track cut length")
    if length > max(row["stock_lengths_mm"]):
        raise ValueError(f"{size} permits cut lengths up to {max(row['stock_lengths_mm']):g} mm")
    minimum, maximum = dimensions["thickness_range_mm"]
    thickness = maximum if thickness is None else positive_mm(thickness, "Sheet thickness")
    if not minimum <= thickness <= maximum:
        raise ValueError(f"{size} requires sheet thickness between {minimum:g} and {maximum:g} mm")
    width, lh, rh = (row[k] for k in ("width_mm", "left_flange_mm", "right_flange_mm"))
    rib_offset, rib_width, rib_height = (row[k] for k in ("rib_toe_offset_mm", "rib_width_mm", "rib_height_mm"))
    web = drywall_web(width, thickness, rib_offset, rib_width, rib_height)
    tip_inset = thickness / 2 if stud else 0
    left_h, right_h = lh-tip_inset, rh-tip_inset
    bend, rib_bend = dimensions["inside_bend_radius_mm"], dimensions["rib_inside_bend_radius_mm"]
    centerline = [(web[0][0], left_h), *web, (web[-1][0], right_h)]
    radii = [0, bend, *([rib_bend] * (len(web)-2)), bend, 0]
    if stud:
        lip = row["lip_mm"]
        centerline = [(-width/2+lip, left_h), *centerline, (width/2-lip, right_h)]
        radii = [0, bend, *radii[1:-1], bend, 0]
        representation = "CW light-gauge steel stud fit section with unequal flanges, return lips and two web ribs"
    else:
        representation = "UW light-gauge steel track fit section with two flanges and two web ribs"
    profile = formed_strip_outline(centerline, thickness, radii)
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update(
        length_mm=length, thickness_mm=thickness, thickness_range_mm=dimensions["thickness_range_mm"],
        inside_bend_radius_mm=bend, rib_inside_bend_radius_mm=rib_bend,
        datum="Section width along X, web underside Y = 0 mm, first cut face Z = 0 mm",
        representation=representation,
        detail="Bend radii and rib ramp spans are selected for the fit model. The CAD uses smooth flanges and an unpunched web.",
    )
    return f'units("mm")\ncomponent = extrude2d({profile},0,{length})\n', result


def complete_slot_centres(length, slot_length, pitch, first):
    end_limit = length - slot_length / 2
    if length <= slot_length:
        raise ValueError("The cut length must enclose at least one complete slot")
    if first is None:
        spans = math.ceil((length - slot_length) / pitch) - 1
        first = (length - spans * pitch) / 2
    elif not slot_length / 2 < first < end_limit:
        raise ValueError("The first slot must lie strictly inside the cut ends")
    count = math.ceil((end_limit - first) / pitch)
    return [first + i * pitch for i in range(count)]


def door_jamb_profile(dimensions, size, length, thickness, first_slot_center=None, unperforated=False):
    row, result = sourced_row(dimensions, DOOR_JAMB_SERIES, size)
    length = positive_mm(length, "Jamb cut length")
    maximum_length = max(row["stock_lengths_mm"])
    if length > maximum_length:
        raise ValueError(f"{size} permits cut lengths up to {maximum_length:g} mm")
    minimum, maximum = dimensions["thickness_range_mm"]
    thickness = maximum if thickness is None else positive_mm(thickness, "Sheet thickness")
    if not minimum <= thickness <= maximum:
        raise ValueError(f"{size} requires sheet thickness between {minimum:g} and {maximum:g} mm")
    if unperforated and first_slot_center is not None:
        raise ValueError("A first slot centre requires a perforated web")
    width, height, bend = row["width_mm"], row["flange_mm"], dimensions["inside_bend_radius_mm"]
    half_wall = thickness / 2
    x = width / 2 - half_wall
    centerline = [(-x, height), (-x, half_wall), (x, half_wall), (x, height)]
    profile = formed_strip_outline(centerline, thickness, [0, bend, bend, 0])
    script = f'extrude2d({profile},0,{length})'
    slot = dimensions["slot"]
    slot_length, slot_width, pitch = (slot[k] for k in ("length_mm", "width_mm", "pitch_mm"))
    across = row["slot_rows_x_mm"]
    centres = []
    if not unperforated and (length > slot_length or first_slot_center is not None):
        centres = complete_slot_centres(length, slot_length, pitch, first_slot_center)
        cutter = f"extrude2d({rounded_rectangle(slot_width, slot_length, slot_width / 2)},{-thickness-1},1) | rot(90,0,0)"
        script += f" | cut({cutter},at={[(xx, 0, z) for xx in across for z in centres]})"
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update(
        length_mm=length, thickness_mm=thickness, thickness_range_mm=dimensions["thickness_range_mm"],
        inside_bend_radius_mm=bend, slot_length_mm=slot_length, slot_width_mm=slot_width, slot_pitch_mm=pitch,
        slot_centres_z_mm=centres, slot_count=len(centres)*len(across),
        datum="Section width along X, web underside Y = 0 mm, first cut face Z = 0 mm",
        representation="UA galvanised steel door-jamb fit section with optional full web slots",
        detail="Selected 2 mm inside bend. Default phase centres the complete slots in the cut length.",
    )
    return f'units("mm")\ncomponent = {script}\n', result


def ceiling_cd_profile(dimensions, size, length, thickness=None, lip_length=None):
    row, result = sourced_row(dimensions, CD_CEILING_SERIES, size)
    length = positive_mm(length, "Channel cut length")
    maximum_length = max(row["stock_lengths_mm"])
    if length > maximum_length:
        raise ValueError(f"{size} permits cut lengths up to {maximum_length:g} mm")
    minimum, maximum = dimensions["thickness_range_mm"]
    thickness = maximum if thickness is None else positive_mm(thickness, "Sheet thickness")
    if not minimum <= thickness <= maximum:
        raise ValueError(f"{size} requires sheet thickness between {minimum:g} and {maximum:g} mm")
    min_lip, max_lip = row["lip_length_range_mm"]
    lip_length = min_lip if lip_length is None else positive_mm(lip_length, "Lip length")
    if not min_lip <= lip_length <= max_lip:
        raise ValueError(f"{size} permits lip lengths between {min_lip:g} and {max_lip:g} mm")
    width, height, bend = (row[k] for k in ("width_mm", "height_mm", "inside_bend_radius_mm"))
    lip_angle = math.radians(row["lip_angle_from_vertical_deg"])
    half_wall = thickness / 2
    half_width = width / 2 - half_wall
    # Locate the sharp bend so the rounded outside reaches the stated overall height.
    trim = (bend + half_wall) * math.tan((math.pi-lip_angle)/2)
    tip_height = height + trim - (bend + thickness)
    lip = (-half_width + lip_length*math.sin(lip_angle), tip_height-lip_length*math.cos(lip_angle))
    rib_bend = row["selected_inside_rib_radius_mm"]
    rib_half_angle = math.radians(row["flange_rib_included_angle_deg"] / 2)
    # Offset the sharp projection to preserve the drawn depth after the rib bend is rounded.
    side_depth = row["flange_rib_depth_mm"] + (rib_bend + half_wall) * (1 / math.sin(rib_half_angle) - 1)
    side_ramp = side_depth * math.tan(rib_half_angle)
    side = [lip, (-half_width, tip_height)]
    for y in reversed(row["flange_rib_centres_mm"]):
        side.extend([(-half_width, y+side_ramp), (-half_width+side_depth, y), (-half_width, y-side_ramp)])
    offset, rib_width, rib_height = (row[k] for k in ("web_rib_toe_offset_mm", "web_rib_width_mm", "web_rib_height_mm"))
    web = drywall_web(width, thickness, offset, rib_width, rib_height)
    centre_rib = row["selected_center_rib_span_mm"] / 2
    across = [*web[:5], (-centre_rib, half_wall), (0, half_wall+rib_height), (centre_rib, half_wall), *web[5:]]
    centerline = [*side, *across, *((-x, y) for x, y in reversed(side))]
    side_radii = [0, bend, *([rib_bend] * (len(side)-2))]
    radii = [*side_radii, bend, *([rib_bend] * (len(across)-2)), bend, *reversed(side_radii)]
    profile = formed_strip_outline(centerline, thickness, radii)
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update(
        length_mm=length, thickness_mm=thickness, thickness_range_mm=dimensions["thickness_range_mm"],
        lip_length_mm=lip_length, lip_length_datum="From the theoretical sharp corner along the lip centreline",
        datum="Section width along X, web underside Y = 0 mm, first cut face Z = 0 mm",
        representation="CD 60 galvanised ceiling channel with angled lips and longitudinal web and flange ribs",
        detail="The centre rib span, web rib ramps and small rib bend radii are selected for the fit model.",
    )
    return f'units("mm")\ncomponent = extrude2d({profile},0,{length})\n', result


def ceiling_ud_profile(dimensions, size, length, thickness=None, height=None):
    row, result = sourced_row(dimensions, UD_CEILING_SERIES, size)
    length = positive_mm(length, "Channel cut length")
    maximum_length = max(row["stock_lengths_mm"])
    if length > maximum_length:
        raise ValueError(f"{size} permits cut lengths up to {maximum_length:g} mm")
    minimum, maximum = dimensions["thickness_range_mm"]
    thickness = maximum if thickness is None else positive_mm(thickness, "Sheet thickness")
    if not minimum <= thickness <= maximum:
        raise ValueError(f"{size} requires sheet thickness between {minimum:g} and {maximum:g} mm")
    minimum_height, maximum_height = row["flange_height_range_mm"]
    height = (minimum_height + maximum_height)/2 if height is None else positive_mm(height, "Flange height")
    if not minimum_height <= height <= maximum_height:
        raise ValueError(f"{size} permits flange heights from {minimum_height:g} to {maximum_height:g} mm")
    width = row["width_mm"]
    y = thickness / 2
    x = width / 2 - y
    rib_half_width = width / 2 - row["web_rib_toe_offset_mm"]
    rib_height = row["selected_web_rib_height_mm"]
    left = [(-x, height), (-x, y), (-rib_half_width, y), (-rib_half_width+rib_height, y+rib_height)]
    centerline = [*left, *((-xx, yy) for xx, yy in reversed(left))]
    rib_bend = row["selected_inside_rib_radius_mm"]
    bend = row["selected_inside_bend_radius_mm"]
    radii = [0, bend, rib_bend, rib_bend, rib_bend, rib_bend, bend, 0]
    profile = formed_strip_outline(centerline, thickness, radii)
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update(
        length_mm=length, thickness_mm=thickness, thickness_range_mm=dimensions["thickness_range_mm"],
        flange_height_mm=height, datum="Section width along X, web underside Y = 0 mm, first cut face Z = 0 mm",
        representation="UD galvanised ceiling channel with straight flanges and a raised central web band",
        detail="The web rise and bend radii are selected for the fit model. The CAD uses smooth flange surfaces.",
    )
    return f'units("mm")\ncomponent = extrude2d({profile},0,{length})\n', result


def drywall_hat_profile(dimensions, size, length, thickness=None, hem_length=None):
    row, result = sourced_row(dimensions, DRYWALL_HAT_SERIES, size)
    length = positive_mm(length, "Hat profile cut length")
    maximum_length = max(row["stock_lengths_mm"])
    if length > maximum_length:
        raise ValueError(f"{size} permits cut lengths up to {maximum_length:g} mm")
    minimum, maximum = dimensions["thickness_range_mm"]
    thickness = minimum if thickness is None else positive_mm(thickness, "Sheet thickness")
    if not minimum <= thickness <= maximum:
        raise ValueError(f"{size} requires sheet thickness between {minimum:g} and {maximum:g} mm")
    hem_nominal, hem_tolerance = row["hem_nominal_mm"], row["hem_tolerance_mm"]
    hem_length = hem_nominal if hem_length is None else positive_mm(hem_length, "Hem return length")
    if not hem_nominal-hem_tolerance <= hem_length <= hem_nominal+hem_tolerance:
        raise ValueError(f"{size} hem return length is {hem_nominal:g} ± {hem_tolerance:g} mm")
    width, body, height = (row[k] for k in ("width_mm", "body_width_mm", "height_mm"))
    half_wall = thickness/2
    r = row["selected_hem_inside_radius_mm"] + half_wall
    # Account for the sheet offset at the polygonal hem so its outside width is exact.
    folds = 32
    x = -width/2 + r + half_wall/math.cos(math.pi/(2*folds))
    y = height-half_wall-r
    arc = [(x+r*math.cos(angle), y+r*math.sin(angle))
           for angle in (-math.pi/2 - math.pi*i/folds for i in range(folds+1))]
    half_body = body/2-half_wall
    toe = row["selected_web_bead_span_mm"]/2
    h = row["selected_web_bead_height_mm"]
    left = [(-width/2+hem_length, y-r), *arc, (-half_body, height-half_wall), (-half_body, half_wall),
            (-toe, half_wall)]
    bend = row["selected_inside_bend_radius_mm"]
    bead_bend = row["selected_web_bead_bend_radius_mm"]
    left_radii = [0, *([None]*(folds+1)), bend, bend, bead_bend]
    centerline = [*left, (0, half_wall+h), *((-xx, yy) for xx, yy in reversed(left))]
    radii = [*left_radii, bead_bend, *left_radii[::-1]]
    profile = formed_strip_outline(centerline, thickness, radii)
    result.update({k: v for k, v in row.items() if k not in ("source", "source_url")})
    result.update(
        length_mm=length, thickness_mm=thickness, thickness_range_mm=dimensions["thickness_range_mm"],
        hem_length_mm=hem_length, inner_web_width_mm=body-2*thickness,
        datum="Section width along X, web underside Y = 0 mm, first cut face Z = 0 mm",
        representation="Galvanised drywall hat profile with folded flange hems and raised web bead",
        detail="The bend radii, bead geometry and 0.3 mm clear gap in each hem are selected for the fit model.",
    )
    return f'units("mm")\ncomponent = extrude2d({profile},0,{length})\n', result


def top_hat_rail_outline(row):
    flange, height = row["width_mm"] / 2, row["height_mm"]
    body, wall = row["body_width_mm"] / 2, row["wall_mm"]
    inner_bend = row["inside_bend_radius_mm"]
    outer_bend = inner_bend + wall
    lip_bend = row.get("inside_lip_bend_radius_mm", inner_bend)
    tip_height = height - row["lip_tip_thickness_mm"]
    underside = height - wall
    if row["lip_taper_angle_deg"] is None:
        bevel_vertices, bevel_radii = [], []
    else:
        slope = math.tan(math.radians(row["lip_taper_angle_deg"]))
        if row.get("continuous_lip_taper", False):
            underside = tip_height - (flange - body) * slope
            bevel_vertices, bevel_radii = [], []
        else:
            begin = flange - (tip_height - underside) / slope
            bevel_vertices, bevel_radii = [(begin, underside)], [0]
    profile = [
        (-flange, height), (wall - body, height), (wall - body, wall), (body - wall, wall),
        (body - wall, height), (flange, height), (flange, tip_height), *bevel_vertices,
        (body, underside), (body, 0), (-body, 0), (-body, underside),
        *((-x, y) for x, y in bevel_vertices), (-flange, tip_height),
    ]
    radii = [0, lip_bend + wall, inner_bend, inner_bend, lip_bend + wall, 0, 0, *bevel_radii,
             lip_bend, outer_bend, outer_bend, lip_bend, *bevel_radii, 0]
    section = dict(
        body_width_mm=2 * body, inside_bend_radius_mm=inner_bend, outside_bend_radius_mm=outer_bend,
        lip_tip_thickness_mm=row["lip_tip_thickness_mm"], lip_taper_angle_deg=row["lip_taper_angle_deg"],
    )
    if "inside_lip_bend_radius_mm" in row:
        section.update(inside_lip_bend_radius_mm=lip_bend, outside_lip_bend_radius_mm=lip_bend + wall)
    if row.get("continuous_lip_taper", False):
        section["continuous_lip_taper"] = True
    return filleted_outline(profile, radii), section


def channel_rail_side(half_width, opening_edge, height, wall, inner, return_depth):
    outer = inner + wall
    if return_depth is None:
        tips = [(opening_edge, height), (opening_edge, height - wall)]
        tip_radii = [0, 0]
    else:
        tips = [(opening_edge, height), (opening_edge, height - return_depth),
                (opening_edge + wall, height - return_depth), (opening_edge + wall, height - wall)]
        tip_radii = [outer, 0, 0, inner]
    side = [(half_width, 0), (half_width, height), *tips,
            (half_width - wall, height - wall), (half_width - wall, wall)]
    return side, [outer, outer, *tip_radii, inner, inner]


def channel_rail_outline(row):
    half_width = row["width_mm"] / 2
    opening = row["opening_mm"]
    height, wall = row["height_mm"], row["wall_mm"]
    inner = row["inside_bend_radius_mm"]
    return_depth = row.get("return_depth_mm")
    section = dict(opening_mm=opening, inside_bend_radius_mm=inner, outside_bend_radius_mm=inner + wall)
    if "short_lip_width_mm" in row:
        short_lip = row["short_lip_width_mm"]
        step = row["lip_step_mm"]
        left_edge = half_width - short_lip
        right_edge = opening - left_edge
        left_height = height - step
        section.update(short_lip_width_mm=short_lip, lip_step_mm=step)
    else:
        left_edge = right_edge = opening / 2
        left_height = height
        section["return_depth_mm"] = return_depth
    right, right_radii = channel_rail_side(half_width, right_edge, height, wall, inner, return_depth)
    left, left_radii = channel_rail_side(half_width, left_edge, left_height, wall, inner, return_depth)
    outline = filleted_outline(right + [(-x, y) for x, y in reversed(left)], right_radii + left_radii[::-1])
    return outline, section


def din_rail(dimensions, size, length, slot_pattern=None, first_slot_center=None):
    standard = dimensions["standard"]
    row, result = sourced_row(dimensions, standard, size)
    length = positive_mm(length, "Rail cut length")
    maximum = positive_mm(dimensions.get("maximum_stock_length_mm", dimensions.get("maximum_cut_length_mm")),
                          "Maximum cut length")
    if length > maximum:
        raise ValueError(f"{size} permits cut lengths up to {maximum:g} mm")
    width, height, wall = row["width_mm"], row["height_mm"], row["wall_mm"]
    if standard in (C_SECTION_RAIL_SERIES, G_SECTION_RAIL_SERIES):
        outline, section = channel_rail_outline(row)
        if standard == C_SECTION_RAIL_SERIES:
            representation = "Steel C-section mounting rail with rounded bends"
        else:
            representation = "Steel G 32 mounting rail with staggered lips and optional full mounting slots"
    else:
        outline, section = top_hat_rail_outline(row)
        if standard == DIN_RAIL_SERIES:
            representation = "Steel TH 35 top-hat mounting rail with rounded bends and optional full mounting slots"
        else:
            representation = "Steel Annex A top-hat mounting rail with rounded bends"
    script = f'extrude2d({outline}, 0, {length})'
    centers = []
    if slot_pattern is None:
        if first_slot_center is not None:
            raise ValueError("A first slot centre requires a slot pattern")
    else:
        if slot_pattern not in row.get("slots", {}):
            raise ValueError(f"{size} has no {slot_pattern} mounting slot pattern")
        slot = row["slots"][slot_pattern]
        slot_length, slot_width, pitch = slot["length_mm"], slot["width_mm"], slot["pitch_mm"]
        centers = complete_slot_centres(length, slot_length, pitch, first_slot_center)
        slot_outline = rounded_rectangle(slot_width, slot_length, slot_width / 2)
        cutter = f"extrude2d({slot_outline}, {-wall - .5}, .5) | rot(90,0,0)"
        script += f" | cut({cutter}, at={[(0, 0, z) for z in centers]})"
        result.update(
            slot_length_mm=slot_length, slot_width_mm=slot_width, slot_pitch_mm=pitch,
            slot_source_url=slot["source_url"],
        )
    result.update(
        length_mm=length, width_mm=width, height_mm=height, wall_mm=wall, **section,
        slot_pattern=slot_pattern, slot_centers_mm=centers,
        datum="Rail along Z with its first cut face at Z = 0 mm and mounting underside at Y = 0 mm",
        representation=representation,
    )
    return f'units("mm")\ncomponent = {script}\n', result


def steel_open_section(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    width = positive_mm(row["width_mm"], "Section width")
    height = positive_mm(row["height_mm"], "Section depth")
    web = positive_mm(row["web_mm"], "Web or leg thickness")
    flange = positive_mm(row["flange_mm"], "Flange or leg thickness")
    root = positive_mm(row["root_radius_mm"], "Root radius")
    if web >= width or flange >= height:
        raise ValueError("Web and flange must fit within the section")
    b, h, w = width / 2, height / 2, web / 2
    f = h - flange
    if standard == STEEL_ANGLE_STANDARD:
        form = "Angle"
        toe = positive_mm(row["toe_radius_mm"], "Toe radius")
        outer_toe = positive_mm(row["outer_toe_radius_mm"], "Outside toe radius") if "outer_toe_radius_mm" in row else 0
        heel = positive_mm(row["heel_radius_mm"], "Outside heel radius") if "heel_radius_mm" in row else 0
        x, y = -b + web, -h + flange
        vertices = [(-b,-h), (b,-h), (b,y), (x,y), (x,h), (-b,h)]
        radii = [heel,outer_toe,toe,root,toe,outer_toe]
        result.update(toe_radius_mm=toe)
        if outer_toe or heel:
            result.update(outer_toe_radius_mm=outer_toe, heel_radius_mm=heel)
        if "reference_toe_radius_mm" in row:
            result["reference_toe_radius_mm"] = row["reference_toe_radius_mm"]
    elif standard == STEEL_TEE_STANDARD:
        form = "Tee"
        toe = positive_mm(row["toe_radius_mm"], "Flange toe radius")
        tip = positive_mm(row["tip_radius_mm"], "Stem tip radius")
        slope = positive_number(row["slope_ratio"], "Flange and stem slope ratio")
        if slope >= 0.1:
            raise ValueError("Expected a tee slope below ten percent")
        tip_x = w - slope * h
        junction_x = (w + slope * f - slope ** 2 * b / 2) / (1 - slope ** 2)
        junction_y = f + slope * (junction_x - b / 2)
        toe_y = f + slope * b / 2
        if not 0 < tip_x < junction_x < b or not -h < junction_y < toe_y < h:
            raise ValueError("The tapered stem and flange must fit the section")
        vertices = [(-b,h), (b,h), (b,toe_y), (junction_x,junction_y), (tip_x,-h),
                    (-tip_x,-h), (-junction_x,junction_y), (-b,toe_y)]
        radii = [0,0,toe,root,tip,tip,root,toe]
        result.update(toe_radius_mm=toe, tip_radius_mm=tip, slope_ratio=slope)
    else:
        if f <= 0:
            raise ValueError("Opposed flanges must leave room for the web")
        form = row["form"]
        if form == "UPE":
            x = -b + web
            vertices = [(-b,-h), (b,-h), (b,-f), (x,-f), (x,f), (b,f), (b,h), (-b,h)]
            radii = [0,0,0,root,root,0,0,0]
        elif form == "UPN":
            toe = positive_mm(row["toe_radius_mm"], "Flange toe radius")
            slope = 0.08 if height <= 300 else 0.05
            flange_datum = 0 if height <= 300 else w
            x = -b + web
            inner_toe = f + slope * (b - flange_datum)
            inner_root = f + slope * (x - flange_datum)
            if not 0 < inner_root < inner_toe < h:
                raise ValueError("Both tapered flanges must fit the channel")
            vertices = [(-b,-h), (b,-h), (b,-inner_toe), (x,-inner_root), (x,inner_root),
                        (b,inner_toe), (b,h), (-b,h)]
            radii = [0,0,toe,root,root,toe,0,0]
            result.update(toe_radius_mm=toe, flange_slope=slope,
                          flange_thickness_from_toe_mm=b - flange_datum)
        elif form == "IPN":
            toe = positive_mm(row["toe_radius_mm"], "Flange toe radius")
            slope = 0.14
            flange_datum = b / 2
            inner_toe = f + slope * (b - flange_datum)
            inner_root = f + slope * (w - flange_datum)
            if not 0 < inner_root < inner_toe < h:
                raise ValueError("Both tapered flanges must fit the I section")
            vertices = [(-b,-h), (b,-h), (b,-inner_toe), (w,-inner_root), (w,inner_root),
                        (b,inner_toe), (b,h), (-b,h), (-b,inner_toe), (-w,inner_root),
                        (-w,-inner_root), (-b,-inner_toe)]
            radii = [0,0,toe,root,root,toe,0,0,toe,root,root,toe]
            result.update(toe_radius_mm=toe, flange_slope=slope,
                          flange_thickness_from_toe_mm=b - flange_datum)
        elif form in ("IPE", "HE"):
            vertices = [(-b,-h), (b,-h), (b,-f), (w,-f), (w,f), (b,f),
                        (b,h), (-b,h), (-b,f), (-w,f), (-w,-f), (-b,-f)]
            radii = [0,0,0,root,root,0,0,0,0,root,root,0]
        else:
            raise ValueError(f"Unknown steel section: {form}")
    profile = filleted_outline(vertices, radii)
    result.update(length_mm=length, width_mm=width, height_mm=height, web_mm=web,
                  flange_mm=flange, root_radius_mm=root, form=form,
                  datum="Section bounding box centered in X and Y, cut end at Z = 0 mm",
                  representation=f"{form} hot-rolled steel section with nominal radii and square cut ends")
    if "reference_section_area_mm2" in row:
        result["reference_section_area_mm2"] = row["reference_section_area_mm2"]
    return f'units("mm")\ncomponent = extrude2d({profile}, 0, {length})\n', result


def aluminium_open_section(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    width = positive_mm(row["width_mm"], "Section width")
    height = positive_mm(row["height_mm"], "Section depth")
    web = positive_mm(row["web_mm"], "Web or leg thickness")
    flange = positive_mm(row["flange_mm"], "Flange or leg thickness")
    root = positive_mm(row["root_radius_mm"], "Root radius")
    edge = positive_mm(row["edge_radius_mm"], "Outer edge radius") if "edge_radius_mm" in row else None
    if web >= width or flange >= height:
        raise ValueError("Web and flange must fit within the section")
    b, h, w = width / 2, height / 2, web / 2
    floor = -h + flange
    form = row["form"]
    if form == "L":
        x = -b + web
        vertices = [(-b,-h), (b,-h), (b,floor), (x,floor), (x,h), (-b,h)]
        radii = [edge,edge,edge,root,edge,edge]
    elif form == "U":
        if web >= b:
            raise ValueError("Opposed channel walls must leave an open slot")
        x = b - web
        vertices = [(-b,-h), (b,-h), (b,h), (x,h), (x,floor),
                    (-x,floor), (-x,h), (-b,h)]
        radii = [edge,edge,edge,edge,root,root,edge,edge]
    elif form == "T":
        vertices = [(-b,-h), (b,-h), (b,floor), (w,floor), (w,h),
                    (-w,h), (-w,floor), (-b,floor)]
        radii = [edge,edge,edge,root,edge,edge,root,edge]
    else:
        raise ValueError(f"Unknown extruded aluminium section: {form}")
    if "corner_radii_mm" in row:
        radii = [positive_mm(radius, "Corner radius") if radius != 0 else 0 for radius in row["corner_radii_mm"]]
        result["corner_radii_mm"] = radii
    elif edge is None:
        raise ValueError("The profile requires an edge radius or individual corner radii")
    else:
        result["edge_radius_mm"] = edge
    profile = filleted_outline(vertices, radii)
    result.update(length_mm=length, width_mm=width, height_mm=height, web_mm=web,
                  flange_mm=flange, root_radius_mm=root, form=form,
                  datum="Section bounding box centered in X and Y, cut end at Z = 0 mm",
                  representation=f"{form} extruded aluminium nominal section with square cut ends")
    return f'units("mm")\ncomponent = extrude2d({profile}, 0, {length})\n', result


def aluminium_t_slot(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    if "max_stock_length_mm" in row:
        maximum = positive_mm(row["max_stock_length_mm"], "Maximum stock length")
        if length > maximum:
            raise ValueError(f"{size} permits cut lengths up to {maximum:g} mm")
        result["max_stock_length_mm"] = maximum
    rectangular = "width_mm" in row
    width = positive_mm(row["width_mm"] if rectangular else row["side_mm"], "Section width")
    depth = positive_mm(row["depth_mm"], "Section depth") if rectangular else width
    mouth = positive_mm(row["mouth_mm"], "Slot opening")
    pocket = positive_mm(row["pocket_mm"], "Slot pocket width")
    bore = positive_mm(row["bore_mm"], "Core bore")
    lip = positive_mm(row["lip_mm"], "Lip depth")
    shoulder = positive_mm(row["pocket_shoulder_depth_mm"], "Pocket shoulder depth")
    floor = positive_mm(row["pocket_floor_depth_mm"], "Pocket floor depth")
    floor_width = positive_mm(row["pocket_floor_width_mm"], "Pocket floor width")
    half = min(width, depth) / 2
    if not 0 < lip < shoulder < floor < half - bore / 2:
        raise ValueError("The slot must have a shoulder and leave room for the bore")
    if not mouth < pocket < (2 * half if rectangular else 2 * (half - shoulder)):
        raise ValueError("The slot pockets must fit within the selected face")
    if floor_width >= min(pocket, 2 * (half - floor)):
        raise ValueError("The slot floors must clear adjacent slots")
    a, b, c = mouth / 2, pocket / 2, floor_width / 2

    def face_outline(span, surface, offsets):
        points = [(-span, surface)]
        for offset in offsets:
            points.extend((x + offset, y) for x, y in [
                (-a, surface), (-a, surface - lip), (-b, surface - lip),
                (-b, surface - shoulder), (-c, surface - floor), (c, surface - floor),
                (b, surface - shoulder), (b, surface - lip), (a, surface - lip), (a, surface),
            ])
        return points

    core = ellipse_outline(bore, bore, segments=96)
    if rectangular:
        pitch = positive_mm(row["slot_pitch_mm"], "Long-face slot pitch")
        void_x = positive_mm(row["web_void_half_width_mm"], "Central cavity half-width")
        void_y = positive_mm(row["web_void_half_height_mm"], "Central cavity half-height")
        void_flat = positive_mm(row["web_void_flat_half_height_mm"], "Central cavity vertical half-side")
        if not pocket < pitch < width - pocket or floor + (pitch + bore) / 2 >= width / 2:
            raise ValueError("The two slot and bore stations must fit within the rectangular section")
        if not void_flat < void_y < depth / 2 or void_x + bore / 2 >= pitch / 2:
            raise ValueError("The central cavity must fit between the core bores")
        offsets = (-pitch / 2, pitch / 2)
        holes = [[(x + offset, y) for x, y in core] for offset in offsets]
        holes.append([(-void_x, -void_flat), (0, -void_y), (void_x, -void_flat),
                      (void_x, void_flat), (0, void_y), (-void_x, void_flat)])
        result.update(slot_pitch_mm=pitch, web_void_half_width_mm=void_x, web_void_half_height_mm=void_y,
                      web_void_flat_half_height_mm=void_flat)
    else:
        offsets = (0,)
        holes = [core]
        result["side_mm"] = width
    face_names = ("top", "right", "bottom", "left")
    slotted_faces = row.get("slotted_faces", face_names)
    if not slotted_faces or len(set(slotted_faces)) != len(slotted_faces) or not set(slotted_faces) <= set(face_names):
        raise ValueError("The slotted faces must be distinct selections from top, right, bottom and left")
    faces = (
        ("top", width / 2, depth / 2, offsets, lambda x, y: (x, y)),
        ("right", depth / 2, width / 2, (0,), lambda x, y: (y, -x)),
        ("bottom", width / 2, depth / 2, offsets, lambda x, y: (-x, -y)),
        ("left", depth / 2, width / 2, (0,), lambda x, y: (-y, x)),
    )
    outline = []
    slot_count = 0
    for face, span, surface, positions, rotate_point in faces:
        active = positions if face in slotted_faces else ()
        slot_count += len(active)
        outline.extend(rotate_point(x, y) for x, y in face_outline(span, surface, active))
    if "closed_face_wall_mm" in row:
        wall = positive_mm(row["closed_face_wall_mm"], "Closed face wall thickness")
        relief_depth = positive_mm(row["closed_face_void_depth_mm"], "Closed face cavity depth")
        relief_floor = positive_mm(row["closed_face_floor_width_mm"], "Closed face cavity floor width") / 2
        if not wall < shoulder < relief_depth < half - bore / 2 or relief_floor >= min(b, half - relief_depth):
            raise ValueError("The closed-face cavity must fit inside the profile and clear the bores")
        for face, _, surface, _, rotate_point in faces:
            if face not in slotted_faces:
                outline_cavity = [(-b, surface - wall), (-b, surface - shoulder),
                                  (-relief_floor, surface - relief_depth), (relief_floor, surface - relief_depth),
                                  (b, surface - shoulder), (b, surface - wall)]
                holes.append([rotate_point(x, y) for x, y in outline_cavity])
        result.update(closed_face_wall_mm=wall, closed_face_void_depth_mm=relief_depth,
                      closed_face_floor_width_mm=2 * relief_floor, closed_face_cavity_count=4 - len(slotted_faces))
    count_text = ("", "One", "Two", "Three", "Four", "Five", "Six")[slot_count]
    result.update(length_mm=length, width_mm=width, depth_mm=depth, mouth_mm=mouth, pocket_mm=pocket, bore_mm=bore,
                  lip_mm=lip, pocket_shoulder_depth_mm=shoulder, pocket_floor_depth_mm=floor,
                  pocket_floor_width_mm=floor_width, slot_count=slot_count, bore_count=len(offsets),
                  slotted_faces=slotted_faces,
                  datum="Section centered in X and Y, cut end at Z = 0 mm",
                  representation=f"{count_text}-slot aluminium mounting profile with selected lip and web geometry")
    if "catalogue_estimated_area_mm2" in row:
        result["catalogue_estimated_area_mm2"] = row["catalogue_estimated_area_mm2"]
    return f'units("mm")\ncomponent = extrude2d({outline}, 0, {length}, holes={holes})\n', result


def timber_section(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    width = positive_mm(row["width_mm"], "Section width")
    depth = positive_mm(row["depth_mm"], "Section depth")
    area = width * depth
    if standard == LVL_STANDARD:
        max_length = positive_mm(dimensions["maximum_length_mm"], "Maximum supplied length")
        if length > max_length:
            raise ValueError(f"{size} permits a cut length up to {max_length:g} mm")
        nominal_veneer = positive_mm(dimensions["nominal_veneer_mm"], "Nominal veneer thickness")
        veneer_count = round(width / nominal_veneer)
        if veneer_count < 7 or not math.isclose(veneer_count * nominal_veneer, width, abs_tol=.01):
            raise ValueError("The thickness must fit at least seven full nominal veneers")
        height_tolerance = 2 if depth < 400 else depth * .005
        thickness_tolerance = 1 if width <= 27 else 2 if width <= 57 else 3
        shape = f"box({width}, {depth}, {length}, z0=0)"
        result.update(
            product=dimensions["product"], strength_class=dimensions["strength_class"], size_series=row["size_series"],
            nominal_veneer_mm=nominal_veneer, nominal_veneer_count=veneer_count, grain_axis="Z",
            reference_moisture_percent=10, reference_moisture_tolerance_percent=2,
            thickness_deviation_mm=[-thickness_tolerance, thickness_tolerance],
            en14374_thickness_deviation_mm=[round(-.4 - .03 * width, 3), round(.8 + .03 * width, 3)],
            face_width_deviation_mm=[-height_tolerance, height_tolerance], length_deviation_mm=[-5, 5],
            short_length_by_request=length < dimensions["normal_minimum_length_mm"],
            representation="Unsanded parallel-veneer LVL beam envelope with square cut ends",
        )
    elif standard == GLULAM_STANDARD:
        lamella = positive_mm(row["lamella_mm"], "Nominal lamella thickness")
        diagonal = positive_mm(row["chamfer_diagonal_mm"], "Diagonal chamfer face width")
        edge = diagonal / math.sqrt(2)
        if 2 * edge >= min(width, depth):
            raise ValueError("The edge bevel must fit within the section")
        lamella_count = round(depth / lamella)
        if lamella_count < 2 or not math.isclose(lamella_count * lamella, depth, abs_tol=0.01):
            raise ValueError("The depth must fit at least two full lamellae of this stock series")
        x, y = width / 2, depth / 2
        profile = [(-x,-y+edge), (-x+edge,-y), (x-edge,-y), (x,-y+edge),
                   (x,y-edge), (x-edge,y), (-x+edge,y), (-x,y-edge)]
        shape = f"extrude2d({profile}, 0, {length})"
        area -= 2 * edge ** 2
        result.update(strength_class=row["strength_class"], lamella_mm=lamella,
                      lamella_count=lamella_count, chamfer_diagonal_mm=diagonal,
                      representation="Glulam beam envelope with longitudinal chamfers and lamella metadata")
        if "delivery_options" in row:
            result["delivery_options"] = row["delivery_options"]
    else:
        finish = row["finish"]
        if finish not in ("Sawn", "Planed"):
            raise ValueError("Timber finish must be Sawn or Planed")
        shape = f"box({width}, {depth}, {length}, z0=0)"
        result.update(finish=finish, representation=f"{finish} rectangular timber with square cut ends")
        if standard == SAWN_SOFTWOOD_STANDARD:
            if finish != "Sawn":
                raise ValueError(f"{standard} requires sawn softwood")
            result.update(reference_moisture_percent=20, target_size_series=row["target_size_series"],
                          thickness_deviation_mm=[-1, 3] if width <= 100 else [-2, 4],
                          face_width_deviation_mm=[-1, 3] if depth <= 100 else [-2, 4])
        elif finish == "Planed" and row.get("tolerance_class") == 2:
            thickness_deviation = 1 if width <= 100 else 1.5 if width <= 300 else 2
            width_deviation = 1 if depth <= 100 else 1.5 if depth <= 300 else 2
            result.update(reference_moisture_percent=20, tolerance_class=2,
                          thickness_deviation_mm=[-thickness_deviation, thickness_deviation],
                          face_width_deviation_mm=[-width_deviation, width_deviation])
    result.update(length_mm=length, width_mm=width, depth_mm=depth, nominal_area_mm2=area,
                  datum="Section centered in X and Y, cut end at Z = 0 mm")
    return f'units("mm")\ncomponent = {shape}\n', result


def laminated_panel_geometry(thickness, length, width, plies, layered):
    directions = {ply["grain"] for ply in plies}
    if len(plies) < 3 or directions != {"L", "T"}:
        raise ValueError("A panel requires at least three plies with longitudinal and transverse grains")
    axes = {"L": "X", "T": "Y"}
    colors = {"L": "(0.77,0.61,0.43)", "T": "(0.60,0.43,0.26)"}
    script = ['units("mm")\n']
    if not layered:
        script.append(f"component = box({length}, {width}, {thickness}, z0=0) | color{colors['L']}\n")
    position = 0
    schedule = []
    for index, ply in enumerate(plies, 1):
        height = positive_mm(ply["thickness_mm"], "Ply thickness")
        grain = ply["grain"]
        end = position + height
        name = f"ply_{index:02d}_{grain.lower()}"
        if layered:
            script.append(f"{name} = box({length}, {width}, {height}, z0={position}) | color{colors[grain]}\n")
        schedule.append(dict(index=index, thickness_mm=height, grain_axis=axes[grain], bottom_mm=position, top_mm=end))
        position = end
    if not math.isclose(position, thickness, rel_tol=0, abs_tol=1e-8):
        raise ValueError(f"The plies must add up to the nominal thickness of {thickness:g} mm")
    return "".join(script), schedule


def clt_panel(dimensions, size, length, width, layered=False):
    row, result = sourced_row(dimensions, CLT_PANEL_SERIES, size)
    length = positive_mm(length, "Panel cut length")
    width = positive_mm(width, "Panel cut width")
    max_length = positive_mm(dimensions["maximum_length_mm"], "Maximum panel length")
    max_width = positive_mm(dimensions["maximum_width_mm"], "Maximum panel width")
    if length > max_length or width > max_width:
        raise ValueError(f"{size} permits cut sizes up to {max_length:g} × {max_width:g} mm")
    thickness = positive_mm(row["thickness_mm"], "Nominal panel thickness")
    script, schedule = laminated_panel_geometry(thickness, length, width, row["plies"], layered)
    result.update(
        manufacturer=dimensions["manufacturer"], technical_assessment_url=dimensions["technical_assessment_url"],
        panel_type=row["panel_type"], construction=row["construction"],
        length_mm=length, width_mm=width, thickness_mm=thickness, layered=layered, plies=schedule,
        datum="Length along X, width along Y, plan centre at X = Y = 0 mm and lower face at Z = 0 mm",
        representation=("Rectangular cross-laminated timber panel with one touching solid per nominal ply"
                        if layered else "Rectangular cross-laminated timber panel envelope with ply metadata"),
    )
    return script, result


def lvl_panel(dimensions, size, length, width, layered=False):
    row, result = sourced_row(dimensions, LVL_PANEL_SERIES, size)
    length = positive_mm(length, "Panel cut length")
    width = positive_mm(width, "Panel cut width")
    max_width = positive_mm(dimensions["maximum_width_mm"], "Maximum panel width")
    length_limit = "maximum_wide_length_mm" if width > dimensions["wide_length_threshold_mm"] else "maximum_length_mm"
    max_length = positive_mm(dimensions[length_limit], "Maximum panel length at this width")
    if width > max_width or length > max_length:
        raise ValueError(f"At the selected width, {size} permits a length up to {max_length:g} mm and width up to {max_width:g} mm")
    thickness = positive_mm(row["thickness_mm"], "Nominal panel thickness")
    script, schedule = laminated_panel_geometry(thickness, length, width, row["plies"], layered)
    thickness_deviation = 1 if thickness <= 27 else 2 if thickness <= 57 else 3
    width_deviation = 2 if width < 400 else width * .005
    result.update(
        manufacturer=dimensions["manufacturer"], product_certificate_url=dimensions["product_certificate_url"],
        nominal_layup=row["layup"], strength_class=row["strength_class"], layered=layered, plies=schedule,
        length_mm=length, width_mm=width, thickness_mm=thickness, maximum_length_at_width_mm=max_length,
        common_width=width in row["common_widths_mm"], certificate_width=width in row["certificate_widths_mm"],
        short_length_by_request=length < dimensions["minimum_normal_length_mm"],
        narrow_width_by_request=width < dimensions["minimum_normal_width_mm"],
        reference_moisture_percent=10, reference_moisture_tolerance_percent=2,
        thickness_deviation_mm=[-thickness_deviation, thickness_deviation],
        width_deviation_mm=[-width_deviation, width_deviation], length_deviation_mm=[-5, 5],
        en14374_thickness_deviation_mm=[round(-.4 - .03 * thickness, 3), round(.8 + .03 * thickness, 3)],
        datum="Length along X, width along Y, plan centre at X = Y = 0 mm and lower face at Z = 0 mm",
        representation=("Unsanded Kerto Q-panel with one touching solid per nominal veneer"
                        if layered else "Unsanded rectangular Kerto Q-panel envelope with veneer metadata"),
    )
    return script, result


def nail(dimensions, size, length, standard, head_diameter=None):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    if standard == RING_NAIL_SERIES or not row.get("custom_length_mm"):
        check_length(row, size, length, "mm")
    shank = result["diameter_mm"] / 2
    default_head = positive_mm(row["head_diameter_mm"], "Head diameter")
    if head_diameter is None:
        head_diameter = default_head
    if head_diameter not in row.get("head_diameters_mm", [default_head]):
        raise ValueError(f"Head diameter {head_diameter:g} mm is unavailable for {size}")
    head = head_diameter / 2
    thickness = positive_mm(row["head_thickness_mm"], "Head thickness")
    angle = positive_number(row["point_angle_deg"], "Point angle (deg)")
    if angle >= 180 or shank >= head:
        raise ValueError("The nail needs a pointed tip and a head wider than the shank")
    profile = [(head, -thickness), (head, 0)]
    if standard == RING_NAIL_SERIES:
        variant = row["variants"][f"{length:g}"]
        length_under_head = positive_mm(variant["length_under_head_mm"], "Length below head")
        ring_length = positive_mm(variant["profiled_length_mm"], "Ringed length")
        neck = positive_mm(row["neck_length_mm"], "Tapered neck length")
        neck_top = positive_mm(row["neck_diameter_mm"], "Maximum neck diameter") / 2
        root = positive_mm(row["root_diameter_mm"], "Ring root diameter") / 2
        crest = positive_mm(row["crest_diameter_mm"], "Ring crest diameter") / 2
        target_pitch = positive_mm(row["ring_pitch_mm"], "CAD ring pitch")
        if not root < shank < crest < neck_top < head:
            raise ValueError("The ring and neck diameters must fit below the nail head")
        point_start = length_under_head - root / math.tan(math.radians(angle / 2))
        ring_start = point_start - ring_length
        count = math.floor(ring_length / target_pitch + 1e-10)
        if ring_start <= neck or not 1 <= count <= 200:
            raise ValueError("The ringed region must fit between the neck and point")
        pitch = ring_length / count
        profile.extend([(neck_top,0), (shank,neck), (shank,ring_start), (root,ring_start)])
        for i in range(count):
            start = ring_start + i * pitch
            profile.extend([(crest,start + 0.6 * pitch), (crest,start + 0.75 * pitch),
                            (root,start + pitch)])
        if point_start > profile[-1][1] + 1e-8:
            profile.append((root, point_start))
        result.update(neck_diameter_mm=2 * neck_top, neck_length_mm=neck,
                      root_diameter_mm=2 * root, crest_diameter_mm=2 * crest,
                      ring_pitch_mm=pitch, ring_count=count, profiled_length_mm=ring_length,
                      representation="Annular ring-shank nail with tapered neck and conical CAD point")
    else:
        # EN 10230-1 Figure 1 dimensions the length from the top of the head.
        length_under_head = length - thickness
        point_start = length_under_head - shank / math.tan(math.radians(angle / 2))
        if point_start <= 0:
            raise ValueError("The tip must fit into the nail length")
        profile.extend([(shank,0), (shank,point_start)])
        result.update(representation="Smooth round-head wire nail with conical CAD point")
    profile.append((0, length_under_head))
    result.update(length_mm=length, length_under_head_mm=length_under_head,
                  overall_length_mm=length_under_head + thickness, head_diameter_mm=2 * head,
                  head_thickness_mm=thickness, point_angle_deg=angle,
                  datum="Underside of head Z = 0 mm, point along +Z")
    return f'units("mm")\ncomponent = revolve({profile}, segs=64)\n', result


def staple(dimensions, size, length, standard):
    row, result = sourced_row(dimensions, standard, size)
    check_length(row, size, length, "mm")
    crown = positive_mm(row["crown_mm"], "Outside crown width")
    wire = positive_mm(row["wire_width_mm"], "Wire width in crown plane")
    depth = positive_mm(row["wire_depth_mm"], "Wire depth")
    length_basic = positive_mm(row["basic_lengths_mm"][f"{length:g}"], "Basic staple length")
    radius = positive_mm(row["outer_bend_radius_mm"], "CAD outer bend radius")
    point_angle = row.get("point_angle_deg")
    if point_angle is None:
        point = positive_mm(row["point_bevel_mm"], "CAD point bevel length")
    else:
        point_angle = positive_number(point_angle, "Staple tip included angle (deg)")
        if point_angle >= 180:
            raise ValueError("The staple tip angle must be below 180 degrees")
        point = wire / (2 * math.tan(math.radians(point_angle / 2)))
    half = crown / 2
    inside = half - wire
    if not wire < radius < half or length_basic - point <= radius:
        raise ValueError("Both staple legs, crown bends and tip bevels must fit the nominal envelope")
    shoulder = length_basic - point
    if point_angle is None:
        leg = [(half, shoulder), (inside, length_basic)]
        representation = "U-shaped construction staple with CAD bend radii and inward bevels"
    else:
        leg = [(half, shoulder), (half - wire / 2, length_basic), (inside, shoulder)]
        result["point_angle_deg"] = point_angle
        representation = "U-shaped construction staple with two symmetric chisel points and CAD bend radii"
    outline = [(-half,0), (half,0), *leg, (inside,wire), (-inside,wire),
               *((-x, z) for x, z in reversed(leg))]
    leg_radii = [0] * len(leg)
    radii = [radius, radius, *leg_radii, radius-wire, radius-wire, *leg_radii]
    profile = filleted_outline(outline, radii)
    result.update(length_mm=length, basic_length_mm=length_basic, crown_mm=crown, wire_width_mm=wire,
                  wire_depth_mm=depth, outer_bend_radius_mm=radius, point_bevel_mm=point,
                  datum="Crown outside contacts Z = 0 mm, legs along +Z",
                  representation=representation)
    return f'units("mm")\ncomponent = extrude2d({profile}, {-depth / 2}, {depth / 2}) | rot(90,0,0)\n', result


def countersunk_type_z_drive(row, radius, land, height, overlap):
    span = positive_mm(row["recess_span_mm"], "Cross recess span")
    width = positive_mm(row["recess_arm_width_mm"], "Cross recess arm width")
    depth = positive_mm(row["recess_depth_mm"], "Cross recess depth")
    diagonal_span = 1.1 * span
    diagonal_width = 0.2 * width
    diagonal_depth = 0.2 * depth
    mouth_radius = math.hypot(span, width) / 2
    diagonal_radius = math.hypot(diagonal_span, diagonal_width) / 2
    floor_scale = 0.48
    if (not width < span or depth >= height or mouth_radius >= radius
            or mouth_radius * floor_scale >= radius - max(0, depth - land)
            or diagonal_radius >= radius - max(0, diagonal_depth - land)):
        raise ValueError("The tapered Type Z recess must fit within the countersunk head")
    mouth = cross_outline(span / 2, width / 2)
    entry_scale = 1 + overlap * (1 - floor_scale) / depth
    entry = [(x * entry_scale, y * entry_scale) for x, y in mouth]
    diagonal = cross_outline(diagonal_span / 2, diagonal_width / 2)
    path = [(0, 0, -overlap), (0, 0, depth)]
    cut = (f" | cut(sweep({entry},{path},scale_end={floor_scale / entry_scale}))"
           f" | cut(extrude2d({diagonal},{-overlap},{diagonal_depth}) | rot(0,0,45))")
    return cut, dict(recess_type="Z", recess_number=row["recess_number"], recess_span_mm=span,
                     recess_arm_width_mm=width, recess_depth_mm=depth, diagonal_span_mm=diagonal_span,
                     diagonal_width_mm=diagonal_width, diagonal_depth_mm=diagonal_depth)


def wood_screw(dimensions, size, length, standard, thread_length=None):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    check_length(row, size, length, "mm")
    crest = result["diameter_mm"] / 2
    root = positive_mm(row["root_diameter_mm"], "Thread root diameter") / 2
    shank = positive_mm(row["shank_diameter_mm"], "Plain shank diameter") / 2
    pitch = positive_mm(row["pitch_mm"], "Thread pitch")
    fraction = row.get("minimum_thread_length_fraction")
    if fraction is None:
        if thread_length is not None:
            raise ValueError(f"{size} uses the threaded length specified in the dimension recipe")
        threaded = positive_mm(row["thread_length_mm"][f"{length:g}"], "Nominal threaded length")
    else:
        minimum = round(length * positive_number(fraction, "Minimum thread length fraction"), 9)
        threaded = minimum if thread_length is None else thread_length
        if not minimum <= threaded < length:
            raise ValueError(f"Thread length must be at least {minimum:g} mm and shorter than {length:g} mm")
    point = positive_mm(row["point_length_mm"], "CAD point length")
    height = positive_mm(row["head_height_mm"], "Head height")
    if not root < crest or not root <= shank <= crest or not point < threaded < length:
        raise ValueError("The screw needs a plain shank, a thread above the core and a pointed end")
    start = length - threaded
    tip_start = length - point
    turns = (tip_start - start) / pitch
    if not 1 <= turns <= 100:
        raise ValueError("Expected 1 to 100 complete or fractional turns in the model")
    overlap = min(pitch / 8, height / 4)
    recess = ""
    if standard == COACH_SCREW_STANDARD:
        flats = positive_mm(row["across_flats_mm"], "Head width across flats")
        if flats <= 2 * shank:
            raise ValueError("The hex head must be wider than the shank")
        head = f"cyl({flats / math.sqrt(3)}, {height}, segs=6, z0={-height})"
        plain_start = -overlap
        result.update(across_flats_mm=flats, datum="Bearing plane Z = 0 mm, point along +Z")
        form = "Hexagon head"
    else:
        diameter = positive_mm(row["head_diameter_mm"], "Countersunk head diameter")
        radius = diameter / 2
        land = max(0, height - (radius - shank))
        under_radius = radius - (height - land)
        if shank >= radius:
            raise ValueError("The countersunk head must be wider than the shank")
        profile = [(radius, 0), (under_radius, height)]
        if land:
            profile.insert(1, (radius, land))
        head = f"revolve({profile}, segs=64)"
        plain_start = height - overlap
        result.update(head_diameter_mm=diameter,
                      datum="Countersunk head top Z = 0 mm, point along +Z")
        if row.get("recess_type") == "Z":
            recess, drive = countersunk_type_z_drive(row, radius, land, height, overlap)
            result.update(drive)
            form = "90-degree flat countersunk head with simplified Type Z drive"
        else:
            depth = positive_mm(row["socket_depth_mm"], "Drive recess depth")
            major = positive_mm(row["socket_major_mm"], "Drive major diameter")
            minor = positive_mm(row["socket_minor_mm"], "Drive minor diameter")
            if not major / 2 < radius - max(0, depth - land) or depth >= height:
                raise ValueError("The hexalobular drive must fit within the countersunk head")
            outline = hexalobular_profile(major, minor)
            recess = f" | cut(extrude2d({outline}, {-overlap}, {depth}))"
            result.update(socket_major_mm=major, socket_minor_mm=minor,
                          socket_depth_mm=depth, socket_number=row["socket_number"])
            form = "90-degree flat countersunk head with hexalobular drive"
    if start <= plain_start + overlap:
        raise ValueError("The shank must extend past the head before the thread starts")
    # Keep the joins inside the end facets of the thread, away from the adjacent ring of vertices.
    thread_overlap = min(overlap, pitch / 16)
    plain = f"cyl({shank}, {start - plain_start + thread_overlap}, segs=64, z0={plain_start})"
    thread = f"thread({root}, {crest}, {pitch}, {turns}, segs=64) | move(0,0,{start})"
    tip = f"revolve({[(root, tip_start - thread_overlap), (root, tip_start), (0, length)]}, segs=64)"
    script = f'units("mm")\ncomponent = {head} | union({plain}) | union({thread}) | union({tip}){recess}\n'
    result.update(length_mm=length, head_height_mm=height, shank_diameter_mm=2 * shank,
                  root_diameter_mm=2 * root, pitch_mm=pitch, threaded_length_mm=threaded,
                  point_length_mm=point,
                  representation=f"{form}, helical thread with approximate flank profile and conical point")
    return script, result


def lifting_eye_ring_mesh(row, outer, inner, centre):
    section_centre,section_radius = (outer+inner)/2,(outer-inner)/2
    top_width,neck_width = row["eye_width_mm"],row["neck_width_mm"]

    segments,sides = 96,24
    points = []
    for i in range(segments):
        angle = math.tau*i/segments
        u,v = math.cos(angle),math.sin(angle)
        half_width = (top_width+(neck_width-top_width)*max(0,-v)**2)/2
        for j in range(sides):
            roll = math.tau*j/sides
            radius = section_centre+section_radius*math.cos(roll)
            points.append((radius*u,half_width*math.sin(roll),centre+radius*v))
    mesh = [f"v {x:.15g} {y:.15g} {z:.15g}\n" for x,y,z in points]
    for i in range(segments):
        start,next_start = i*sides,(i+1)%segments*sides
        for j in range(sides):
            k = (j+1)%sides
            a,b,c,d = start+j+1,next_start+j+1,next_start+k+1,start+k+1
            mesh.extend((f"f {a} {c} {b}\n",f"f {a} {d} {c}\n"))
    return "".join(mesh)


def lifting_eye_bolt(dimensions, size, shank_length=None, relief_length=None, relief_diameter=None):
    size = size.strip().upper().replace("×","x").replace("X","x")
    row, result = sourced_row(dimensions,LIFTING_EYE_BOLT_STANDARD,size)
    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    nominal_length,length_tol = row["shank_length_mm"],row["shank_length_tolerance_mm"]
    length = nominal_length if shank_length is None else positive_mm(shank_length,"Shank length")
    if not nominal_length-length_tol <= length <= nominal_length+length_tol:
        raise ValueError(f"{size} permits a shank length of {nominal_length-length_tol:g} to {nominal_length+length_tol:g} mm")
    max_relief = row["relief_length_max_mm"]
    relief_length = max_relief/2 if relief_length is None else positive_mm(relief_length,"Relief length")
    if relief_length > max_relief:
        raise ValueError(f"{size} permits a relief length of up to {max_relief:g} mm")
    min_relief,max_relief_diameter = row["relief_diameter_mm"]
    relief_diameter = max_relief_diameter if relief_diameter is None else positive_mm(relief_diameter,"Relief diameter")
    if not min_relief <= relief_diameter <= max_relief_diameter:
        raise ValueError(f"{size} permits a relief diameter of {min_relief:g} to {max_relief_diameter:g} mm")
    outer,inner = row["eye_outer_diameter_mm"]/2,row["eye_inner_diameter_mm"]/2
    centre = row["eye_top_height_mm"]-outer
    collar,collar_height = row["collar_diameter_mm"]/2,row["collar_height_mm"]
    neck_width = row["neck_width_mm"]

    shank = major/2
    relief = relief_diameter/2
    tip = min(.55*pitch,shank/4)
    ramp = min((shank-relief)/2,relief_length/2)
    shoulder = min(collar_height/4,(collar-neck_width/2)/2)
    section = [(0,-length),(shank-tip,-length),(shank,-length+tip),
               (shank,-relief_length-ramp),(relief,-relief_length),(relief,0),
               (collar,0),(collar,collar_height-shoulder)]
    section.extend((collar-shoulder+shoulder*math.cos(math.pi*i/16),
                    collar_height-shoulder+shoulder*math.sin(math.pi*i/16)) for i in range(1,9))
    section.extend(((0,collar_height),(0,-length)))
    # All clipping planes are buried within the collar. Alternate the buried
    # cut and collar sampling if Sculta encounters a singular CSG triangle.
    scripts = tuple(
        'units("mm")\n'
        f'_eye = load("profile.obj") | cut(box({4*outer},{4*outer},{2*outer},z0={collar_height*fraction-2*outer}))\n'
        f'Eye_bolt = revolve({section}, segs={samples}) | union(_eye)\n'
        for fraction,samples in ((.125,96),(.15,80),(.1,128),(.2,72),(.09,112),(.17,64))
    )
    result.update(row,shank_length_mm=length,thread_relief_length_mm=relief_length,
                  thread_relief_diameter_mm=relief_diameter,eye_centre_height_mm=centre,
                  collar_fillet_radius_mm=shoulder,thread_envelope="Smooth nominal major diameter with lead chamfer",
                  datum="Collar bearing face at Z = 0 mm, shank below and eye bore along Y",
                  representation="Nominal DIN 580 lifting eye bolt with simplified forged transitions")
    return scripts,lifting_eye_ring_mesh(row,outer,inner,centre),result


def lifting_eye_nut(dimensions, size, bore_mode="minor"):
    size = size.strip().upper().replace("×","x").replace("X","x")
    row, result = sourced_row(dimensions,LIFTING_EYE_NUT_STANDARD,size)
    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    minor = major-5*math.sqrt(3)*pitch/8
    if bore_mode not in ("minor","major"):
        raise ValueError("Choose a basic minor-diameter bore or a major-diameter envelope")
    bore = (minor if bore_mode == "minor" else major)/2
    outer,inner = row["eye_outer_diameter_mm"]/2,row["eye_inner_diameter_mm"]/2
    centre = row["eye_top_height_mm"]-outer
    collar,collar_height = row["collar_diameter_mm"]/2,row["collar_height_mm"]
    shoulder = min(collar_height/4,(collar-row["neck_width_mm"]/2)/2)
    section = [(0,0),(collar,0),(collar,collar_height-shoulder)]
    section.extend((collar-shoulder+shoulder*math.cos(math.pi*i/16),
                    collar_height-shoulder+shoulder*math.sin(math.pi*i/16)) for i in range(1,9))
    section.extend(((0,collar_height),(0,0)))

    # Stop inside the open eye, before the ring crown.
    lead = min(.35*pitch,(collar-bore)/4)
    bore_profile = [(0,-pitch),(bore+lead,-pitch),(bore+lead,0),
                    (bore,lead),(bore,centre),(0,centre),(0,-pitch)]
    scripts = tuple(
        'units("mm")\n'
        f'_eye = load("profile.obj") | cut(box({4*outer},{4*outer},{2*outer},z0={collar_height*fraction-2*outer}))\n'
        f'Eye_nut = revolve({section}, segs={samples}) | union(_eye) | cut(revolve({bore_profile}, segs={drill_samples}))\n'
        for fraction,samples,drill_samples in ((.125,96,72),(.15,80,96),(.1,128,112),
                                               (.2,72,80),(.09,112,64),(.17,64,128))
    )
    result.update(row,eye_centre_height_mm=centre,collar_fillet_radius_mm=shoulder,
                  thread_minor_diameter_mm=minor,thread_bore_diameter_mm=2*bore,thread_bore_mode=bore_mode,
                  mount_entry_diameter_mm=2*(bore+lead),mount_entry_chamfer_mm=lead,
                  datum="Collar bearing face at Z = 0 mm, internal mounting bore along Z and eye bore along Y",
                  representation="Nominal DIN 582 lifting eye nut with a smooth internal thread envelope and simplified forged transitions")
    return scripts,lifting_eye_ring_mesh(row,outer,inner,centre),result


def forged_eye_bolt(dimensions, size, opening=None, eye_section=None, collar_diameter=None,
                    collar_thickness=None, runout_radius=None):
    size = size.strip().upper().replace("×","x").replace("X","x")
    row, result = sourced_row(dimensions,FORGED_EYE_BOLT_STANDARD,size)
    min_opening,max_section = row["eye_opening_min_mm"],row["eye_section_max_mm"]
    min_collar,min_radius = row["collar_diameter_min_mm"],row["runout_radius_min_mm"]
    opening = min_opening if opening is None else positive_mm(opening,"Eye opening")
    eye_section = max_section if eye_section is None else positive_mm(eye_section,"Eye cross-section diameter")
    collar_diameter = min_collar if collar_diameter is None else positive_mm(collar_diameter,"Collar diameter")
    if opening < min_opening or eye_section > max_section or collar_diameter < min_collar:
        raise ValueError(f"{size} permits an eye opening of at least {min_opening:g} mm, an eye section up to "
                         f"{max_section:g} mm and a collar diameter of at least {min_collar:g} mm")

    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    minor = major-1.226869*pitch
    shank = (minor-.3)/2
    thread_r = major/2
    runout_drop = thread_r-shank
    radius = max(min_radius,runout_drop) if runout_radius is None else positive_mm(runout_radius,"Run-out radius")
    thickness = .18*collar_diameter if collar_thickness is None else positive_mm(collar_thickness,"Collar thickness")
    collar = collar_diameter/2
    runout,length = row["first_thread_distance_mm"],row["shank_length_mm"]
    if radius < min_radius or radius < runout_drop or radius >= min(collar-shank,thickness):
        raise ValueError("The radius must reach the thread envelope and leave a collar bearing face")
    arc = math.acos(1-runout_drop/radius)
    runout_top = -runout+radius*math.sin(arc)
    if runout_top >= 0:
        raise ValueError("The run-out arc must fit between the first thread and the collar bearing face")

    tip = min(.55*pitch,thread_r/4)
    profile = [(0,-length),(thread_r-tip,-length),(thread_r,-length+tip)]
    profile.extend((shank+radius*(1-math.cos(a)),runout_top-radius*math.sin(a))
                   for a in (arc*i/12 for i in range(12,-1,-1)))
    profile.extend((shank+radius*(1-math.cos(a)),radius*(1-math.sin(a)))
                   for a in (math.pi*i/24 for i in range(13)))
    profile.extend(((collar,0),(collar,thickness)))
    # The collar crown uses a hemispherical profile. Position the eye just
    # above its apex so the shoulder preserves the full circular opening.
    profile.extend((collar*math.cos(a),thickness+collar*math.sin(a))
                   for a in (math.pi*i/48 for i in range(1,24)))
    shoulder_top = thickness+collar
    profile.extend(((0,shoulder_top),(0,-length)))
    section_r = eye_section/2
    major_eye_r = opening/2+section_r
    eye_centre = shoulder_top+opening/2+.04*eye_section
    eye_bottom = eye_centre-major_eye_r-section_r
    if eye_bottom <= radius:
        raise ValueError("The eye section must clear the collar recess. Increase the collar thickness")
    scripts = tuple(
        'units("mm")\n'
        f'_eye = torus({major_eye_r},{section_r},segs={around},rings={across}) | rot(90,0,0) | move(0,0,{eye_centre})\n'
        f'Eye_bolt = revolve({profile}, segs={collar_steps}) | union(_eye)\n'
        for around,across,collar_steps in ((96,32,96),(80,24,112),(112,32,80),(128,40,128),(96,40,72),(72,20,104))
    )
    result.update(row,eye_opening_mm=opening,eye_section_mm=eye_section,eye_outer_diameter_mm=opening+2*eye_section,
                  eye_centre_height_mm=eye_centre,eye_top_height_mm=eye_centre+major_eye_r+section_r,
                  collar_diameter_mm=collar_diameter,collar_thickness_mm=thickness,
                  under_collar_radius_mm=radius,collar_recess_diameter_mm=2*(shank+radius),
                  basic_external_root_diameter_mm=minor,reduced_shank_diameter_mm=2*shank,
                  runout_top_mm=runout_top,thread_envelope="Smooth nominal major diameter with circular run-out and lead chamfer",
                  datum="Collar bearing face at Z = 0 mm, shank below and eye bore along Y",
                  representation="ISO 3266 dimensional eye bolt with a recessed collar and nominal thread envelope")
    return scripts,result


def shackle_arm_mesh(stations, radius):
    sides = 48
    ring = [(radius*math.cos(a),radius*math.sin(a))
            for a in (math.tau*i/sides for i in range(sides))]
    vertices = [f"v {x+nx*u:.15g} {v:.15g} {z+nz*u:.15g}\n"
                for x,z,nx,nz in stations for u,v in ring]
    faces = ["f "+" ".join(str(i) for i in range(sides,0,-1))+"\n"]
    for start in range(0,(len(stations)-1)*sides,sides):
        for i in range(sides):
            a,b = start+i+1,start+(i+1)%sides+1
            faces.extend((f"f {a} {b} {b+sides}\n",f"f {a} {b+sides} {a+sides}\n"))
    start = (len(stations)-1)*sides
    faces.append("f "+" ".join(str(start+i) for i in range(1,sides+1))+"\n")
    return "".join(vertices+faces)


def bow_shackle_stem(leg_x, crown_x, stem_start, crown_z):
    span = crown_z-stem_start
    widening = crown_x-leg_x
    stations = []
    for i in range(25):
        t = i/24
        x = leg_x+widening*t*t*(3-2*t)
        dx = 6*widening*t*(1-t)
        tangent = math.hypot(dx,span)
        stations.append((-x,stem_start+span*t,-span/tangent,-dx/tangent))
    return stations


def shackle_pin_geometry(pin_type, diameter, end, clearance_bore, eye_radius, eye_steps, cut_steps):
    r = diameter/2
    rotate = " | rot(0,90,0)"
    projection = .13*diameter
    tip = end+projection
    receipt = dict(pin_type=pin_type,pin_projection_mm=projection)

    if pin_type in ("V","W"):
        angles = [math.tau*i/64 for i in range(64)]
        handle_half = .18*diameter
        if pin_type == "W":
            collar_height = .16*diameter
            start = -end-collar_height
            centre = start-.58*diameter
            outline = convex_hull_2d(
                [(centre+.41*diameter*math.cos(a),.41*diameter*math.sin(a)) for a in angles]
                + [(start+.10*diameter,-.36*diameter),(start+.10*diameter,.36*diameter)]
            )
            shoulder = f'_shoulder = cyl({.68*diameter},{collar_height+.05*diameter},segs={eye_steps},z0={start}){rotate}'
            components = [shoulder]
            join = " | union(_shoulder)"
            shaft_start = -end
            hole_r = .17*diameter
        else:
            centre = -end-.32*diameter
            head_r = .65*diameter
            edge = math.sqrt(head_r*head_r-(.32*diameter)**2)
            outline = convex_hull_2d([(centre+head_r*math.cos(a),head_r*math.sin(a))
                                      for a in angles if math.cos(a)<.32/.65]+[(-end,-edge),(-end,edge)])
            components,join = [],""
            shaft_start = -end-.09*diameter
            hole_r = .19*diameter
        hole = [[(centre+hole_r*math.cos(a),hole_r*math.sin(a)) for a in angles]]
        components.extend((
            f'_handle = extrude2d({outline},{-handle_half},{handle_half},holes={hole}) | rot(90,0,0)',
            f'Screw_pin = cyl({r},{tip-shaft_start},segs={cut_steps},z0={shaft_start}){rotate}{join} | union(_handle)',
        ))
        receipt.update(handle_hole_diameter_mm=2*hole_r,handle_hole_centre_x_mm=centre)
        return components,None,receipt

    if pin_type == "X":
        flats = 1.52*diameter
        hex_r = flats/math.sqrt(3)
        head_length,nut_length = .58*diameter,.79*diameter
        hole = .22*diameter
        cross_x = end+nut_length+.65*hole
        tip = cross_x+.9*hole
        pin_profile = [(0,-end-.1*diameter),(r,-end-.1*diameter),(r,tip-.14*diameter),
                       (.84*r,tip),(0,tip),(0,-end-.1*diameter)]
        pin_axis = f"revolve({pin_profile},segs={cut_steps}){rotate}"
        head = f"cyl({hex_r},{head_length},segs=6,z0={-end-head_length}){rotate}"
        drill = f"cyl({hole/2},{1.4*diameter},segs={cut_steps},z0={-.7*diameter}) | rot(90,0,0) | move({cross_x},0,0)"
        nut = (f"cyl({hex_r},{nut_length},segs=6,z0=0)"
               f" | cut(cyl({r},{nut_length+2},segs={cut_steps},z0=-1))")
        # Reuse the split-pin outline in the selected shackle hardware size.
        retainer, _ = split_pin(dict(leg_span_mm=.82*hole,leg_gap_mm=.12*hole,strip_depth_mm=.36*hole,
                                     head_width_mm=1.42*hole,head_length_mm=1.14*hole,leg_extension_mm=.38*hole),
                                {"diameter_mm":hole},1.16*diameter)
        retainer_shape = retainer.splitlines()[1].removeprefix("component = ")
        components = [
            f'Bolt_pin = {pin_axis} | union({head}) | cut({drill})',
            f'Hex_nut = {nut} {rotate} | move({end},0,0)',
            f'Split_retainer = {retainer_shape} | rot(-90,0,0) | move({cross_x},{-.57*diameter},0)',
        ]
        receipt.update(pin_projection_mm=tip-end,hex_width_mm=flats,nut_thickness_mm=nut_length,
                       retainer_bore_mm=hole,retainer_bore_axis_x_mm=cross_x)
        return components,None,receipt

    head_r = min(.74*diameter,.44*2*eye_radius)
    depth = head_r-r
    seat_depth = head_r-clearance_bore/2
    slot_width,slot_depth = .16*diameter,.3*depth
    head = [(0,-end),(head_r,-end),(r,-end+depth),(r,tip),(0,tip),(0,-end)]
    seat = [(0,-end-diameter),(head_r,-end-diameter),(head_r,-end),
            (clearance_bore/2,-end+seat_depth),(0,-end+seat_depth),(0,-end-diameter)]
    tool = f"revolve({seat},segs={cut_steps}){rotate}"
    slot = f"box({2.05*head_r},{slot_width},{slot_depth+diameter},z0={-end-diameter}){rotate}"
    components = [f'Slotted_pin = revolve({head},segs={cut_steps}){rotate} | cut({slot})']
    receipt.update(head_diameter_mm=2*head_r,countersink_included_angle_deg=90,countersink_depth_mm=seat_depth,
                   head_depth_mm=depth,slot_width_mm=slot_width,slot_depth_mm=slot_depth)
    return components,tool,receipt


def shackle(dimensions, size, body_diameter=None, pin_diameter=None, eye_gap=None, eye_diameter=None,
            inside_length=None, clearance_bore=None, *, body_form="dee", bow_radius=None, pin_type="W"):
    row, result = sourced_row(dimensions,SHACKLE_STANDARD,size)
    actual = []
    for field,value,label in (
        ("body_diameter_mm",body_diameter,"Body diameter"),("pin_diameter_mm",pin_diameter,"Pin diameter"),
        ("eye_gap_mm",eye_gap,"Eye gap"),("eye_outer_diameter_mm",eye_diameter,"Eye diameter"),
    ):
        minimum,typical,maximum = row[field]
        value = typical if value is None else positive_mm(value,label)
        if not minimum <= value <= maximum:
            raise ValueError(f"{size} permits {label.lower()} from {minimum:g} to {maximum:g} mm")
        actual.append(value)

    if pin_type not in ("V","W","X","Y"):
        raise ValueError("Choose pin type V, W, X or Y")
    d,pin,gap,eye = actual
    minimum_length = row["inside_length_min_mm"]
    length = row["inside_length_typical_mm"] if inside_length is None else positive_mm(inside_length,"Inside length")
    if length < minimum_length:
        raise ValueError(f"{size} requires an inside length of at least {minimum_length:g} mm")
    bore_max = max(1.1*pin,pin+1.5)
    bore = pin+min(.025*pin,.5) if clearance_bore is None else positive_mm(clearance_bore,"Clearance bore")
    if not pin <= bore <= bore_max:
        raise ValueError(f"The clearance bore must be between {pin:g} and {bore_max:g} mm")

    body_r,eye_r,pin_r = d/2,eye/2,pin/2
    leg_x = (gap+d)/2
    eye_thickness = 1.08*d
    pin_end = gap/2+eye_thickness
    stem_start = bore/2+.1*(eye_r-bore/2)
    if body_form == "dee":
        if bow_radius is not None:
            raise ValueError("The dee crown radius is half the eye gap")
        crown_radius = gap/2
    elif body_form == "bow":
        minimum_radius = row["bow_inner_diameter_min_mm"]/2
        crown_radius = minimum_radius if bow_radius is None else positive_mm(bow_radius,"Bow radius")
        if crown_radius < minimum_radius or crown_radius <= gap/2:
            raise ValueError(f"{size} requires an inner bow radius of at least {minimum_radius:g} mm and wider than half the eye gap")
    else:
        raise ValueError("Choose a dee or bow body")

    crown_z = length+pin_r-crown_radius
    if math.hypot(stem_start,body_r) >= eye_r or crown_z <= stem_start:
        raise ValueError("The chosen dimensions must leave an intact eye and enough straight leg above it")

    centreline_radius = crown_radius+body_r
    angles = (math.pi*i/64 for i in range(64,-1,-1))
    crown = [(centreline_radius*math.cos(a),crown_z+centreline_radius*math.sin(a),math.cos(a),math.sin(a))
             for a in angles]
    if body_form == "bow":
        if (crown_z-stem_start)**2 <= 6*(crown_radius-gap/2)*body_r:
            raise ValueError("Increase the inside length to leave room for the round body through the bow transition")
        left = bow_shackle_stem(leg_x,centreline_radius,stem_start,crown_z)[:-1]
        right = [(-x,z,-nx,nz) for x,z,nx,nz in reversed(left)]
        stations = [*left,*crown,*right]
    else:
        stations = [(-leg_x,stem_start,-1,0),*crown,(leg_x,stem_start,1,0)]
    scripts = []
    for eye_steps,cut_steps in ((96,80),(80,96),(112,72),(64,88),(128,64),(72,112)):
        rotate = " | rot(0,90,0)"
        right_bore = bore if pin_type == "X" else pin
        bores = [
            f"cyl({bore/2},{eye_thickness+2},segs={cut_steps},z0={-pin_end-1}){rotate}",
            f"cyl({right_bore/2},{eye_thickness+2},segs={cut_steps},z0={gap/2-1}){rotate}",
        ]
        pin_parts,seat,pin_receipt = shackle_pin_geometry(pin_type,pin,pin_end,bore,eye_r,eye_steps,cut_steps)
        if seat:
            bores.append(seat)
        cuts = "".join(f" | cut({tool})" for tool in bores)
        script = [
            'units("mm")',
            '_arm = load("profile.obj")',
            f'_left = cyl({eye_r},{eye_thickness},segs={eye_steps},z0={-pin_end}){rotate}',
            f'_right = cyl({eye_r},{eye_thickness},segs={eye_steps},z0={gap/2}){rotate}',
            f'Shackle_body = _arm | union(_left) | union(_right){cuts}',
            *pin_parts,
        ]
        scripts.append('\n'.join(script)+'\n')
    result.update(body_diameter_mm=d,pin_diameter_mm=pin,eye_gap_mm=gap,eye_outer_diameter_mm=eye,
                  grade_designations_t=row["grade_designations_t"],inside_length_mm=length,eye_thickness_mm=eye_thickness,
                  clearance_bore_mm=bore,clearance_bore_max_mm=bore_max,right_eye_bore_mm=right_bore,
                  thread_bore_envelope_mm=None if pin_type == "X" else pin,
                  pin_grip_width_mm=2*pin_end,inside_crown_radius_mm=crown_radius,body_form=body_form,
                  datum="Pin on X, with its axis at Y = Z = 0 mm and crown in positive Z",
                  representation=f"ISO 2415 {body_form} shackle with a coaxially bored body and separate Type {pin_type} hardware",
                  **pin_receipt)
    return tuple(scripts),shackle_arm_mesh(stations,body_r),result


def open_turnbuckle_body(dimensions, size, length=None, end_diameter=None, frame_width=None, window_width=None,
                         rail_depth=None, thread_depth=None, end_length=None, bore_mode="minor"):
    size = size.strip().upper()
    row, result = sourced_row(dimensions,OPEN_TURNBUCKLE_STANDARD,size)
    actual = []
    for field,value,label in (
        ("length_mm",length,"Body length"),("end_diameter_mm",end_diameter,"End diameter"),
        ("frame_width_mm",frame_width,"Frame width"),("window_width_mm",window_width,"Window width"),
    ):
        minimum,nominal,maximum = row[field]
        value = nominal if value is None else positive_mm(value,label)
        if not minimum <= value <= maximum:
            raise ValueError(f"{size} permits {label.lower()} from {minimum:g} to {maximum:g} mm")
        actual.append(value)

    length,end_diameter,frame_width,window_width = actual
    minimum_rail = row["rail_depth_min_mm"]
    minimum_thread = row["thread_depth_min_mm"]
    maximum_end = row["end_cylinder_length_max_mm"]
    rail_depth = minimum_rail if rail_depth is None else positive_mm(rail_depth,"Rail section depth")
    engagement = minimum_thread if thread_depth is None else positive_mm(thread_depth,"Thread engagement depth")
    end_length = maximum_end if end_length is None else positive_mm(end_length,"End cylinder length")
    if rail_depth < minimum_rail or engagement < minimum_thread or end_length > maximum_end:
        raise ValueError(f"{size} requires at least {minimum_rail:g} mm of rail depth and {minimum_thread:g} mm of thread depth, "
                         f"and at most {maximum_end:g} mm of cylindrical end length")

    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    minor = major-5*math.sqrt(3)*pitch/8
    if bore_mode not in ("minor","major"):
        raise ValueError("Choose a basic minor-diameter bore or a major-diameter envelope")
    bore = (minor if bore_mode == "minor" else major)/2
    half,end_r = length/2,end_diameter/2
    end_wall = end_r-bore
    central_y = (frame_width+window_width)/4
    central_ry = (frame_width-window_width)/4
    central_rx = rail_depth/2
    end_y,end_rx,end_ry = (end_r+bore)/2,min(central_rx,end_wall/4),min(central_ry,end_wall/4)
    blend = min(engagement-end_length,(half-engagement)/2)
    if blend <= 0 or central_ry <= 0 or min(end_r,window_width/2)<=bore:
        raise ValueError("Leave a positive open window, end wall thickness and room for both rail transitions")
    blend_start = half-engagement-blend
    blend_end = half-engagement+.6*blend
    if blend_start <= 0:
        raise ValueError("The thread engagements must leave a straight window between them")

    section = []
    for i in range(13):
        t = i/12
        z = blend_start+t*(blend_end-blend_start)
        ease = t*t*(3-2*t)
        section.append((z,central_y+ease*(end_y-central_y),
                        central_rx+ease*(end_rx-central_rx),central_ry+ease*(end_ry-central_ry)))
    stations = [(-z,y,rx,ry) for z,y,rx,ry in reversed(section)]+section

    shoulder = min(.38*end_wall,(frame_width/2-end_r)/3)
    grip_start = half-engagement
    end_profile = [(0,grip_start),(end_r,grip_start),(end_r+shoulder,grip_start+.35*(engagement-end_length)),
                   (end_r,half-end_length),(end_r,half),(0,half),(0,grip_start)]
    lead = min(.35*pitch,end_wall/3)
    drill = [(0,-half-pitch),(bore+lead,-half-pitch),(bore+lead,-half),(bore,-half+lead),
             (bore,half-lead),(bore+lead,half),(bore+lead,half+pitch),(0,half+pitch),(0,-half-pitch)]
    scripts = []
    for rail_steps,end_steps,bore_steps in ((48,96,80),(40,80,96),(56,112,72),(32,64,88),(52,72,112),(44,128,64)):
        ring = [(math.cos(a),math.sin(a)) for a in (math.tau*i/rail_steps for i in range(rail_steps))]
        contours = [(z,[(rx*c,y+ry*v) for c,v in ring]) for z,y,rx,ry in stations]
        rail = f"loft({contours},segs={rail_steps},align=false)"
        head = f"revolve({end_profile},segs={end_steps})"
        scripts.append(
            'units("mm")\n'
            f'_rail = {rail}\n'
            f'_head = {head}\n'
            'Turnbuckle_body = _rail | union(_rail | rot(0,0,180)) | union(_head) | union(_head | rot(0,180,0))'
            f' | cut(revolve({drill},segs={bore_steps}))\n'
        )
    result.update(length_mm=length,end_diameter_mm=end_diameter,frame_width_mm=frame_width,
                  window_width_mm=window_width,rail_depth_mm=rail_depth,thread_engagement_mm=engagement,
                  end_cylinder_length_mm=end_length,thread_major_diameter_mm=major,thread_pitch_mm=pitch,
                  thread_minor_diameter_mm=minor,thread_bore_diameter_mm=2*bore,bore_mode=bore_mode,
                  entry_chamfer_mm=lead,negative_z_thread_hand="left",positive_z_thread_hand="right",
                  datum="Thread axis on Z with the frame centred at Z = 0 mm",
                  representation="DIN 1480 open turnbuckle body with smooth coaxial thread envelopes")
    return tuple(scripts),result


def closed_turnbuckle_body(dimensions, size, length=None, outside=None, wall=None, end_diameter=None,
                           thread_depth=None, inspection_offset=None, wrench_hole=None, inspection_hole=None,
                           bore_mode="minor"):
    size = size.strip().upper().replace("×","x").replace("X","x")
    row, result = sourced_row(dimensions,CLOSED_TURNBUCKLE_STANDARD,size)
    actual = []
    for field,value,label in (
        ("body_length_mm",length,"Body length"),("outer_diameter_mm",outside,"Outer diameter"),
        ("wall_thickness_mm",wall,"Wall thickness"),("wrench_hole_mm",wrench_hole,"Wrench hole"),
        ("inspection_hole_mm",inspection_hole,"Inspection hole"),
    ):
        minimum,nominal,maximum = row[field]
        value = nominal if value is None else positive_mm(value,label)
        if minimum is not None and not minimum <= value <= maximum:
            raise ValueError(f"{size} permits {label.lower()} from {minimum:g} to {maximum:g} mm")
        actual.append(value)

    length,outside,wall,wrench_hole,inspection_hole = actual
    half,outer = length/2,outside/2
    body_bore = outer-wall
    minimum_end = row["end_diameter_min_mm"]
    if minimum_end is None:
        if end_diameter is not None:
            raise ValueError("The round-bar form has an uninterrupted outside diameter")
        end_diameter = outside
    else:
        end_diameter = minimum_end if end_diameter is None else positive_mm(end_diameter,"End diameter")
        if not minimum_end <= end_diameter <= outside:
            raise ValueError(f"{size} permits an end diameter of {minimum_end:g} to {outside:g} mm")

    minimum_engagement = row["thread_depth_min_mm"]
    engagement = minimum_engagement if thread_depth is None else positive_mm(thread_depth,"Thread engagement depth")
    offset = row["inspection_offset_typical_mm"]
    offset = offset if inspection_offset is None else positive_mm(inspection_offset,"Inspection offset")
    if engagement < minimum_engagement or offset <= engagement:
        raise ValueError("The thread engagement must meet the tabulated minimum and end before the inspection-hole centre")
    check_z = half-offset
    if check_z < (wrench_hole+inspection_hole)/2:
        raise ValueError("Leave room between the centre wrench hole and both inspection holes")

    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    minor = major-5*math.sqrt(3)*pitch/8
    if bore_mode not in ("minor","major"):
        raise ValueError("Choose a basic minor-diameter bore or a major-diameter envelope")
    entry = major/2
    bore = (minor if bore_mode == "minor" else major)/2
    if body_bore <= bore or end_diameter/2 <= entry:
        raise ValueError("Leave a positive bore step and end wall thickness")
    chamfer = (entry-bore)/math.sqrt(3)
    shoulder = half-engagement
    if chamfer >= engagement:
        raise ValueError("The entry chamfer must fit within the selected engagement")

    end_r = end_diameter/2
    external = [(outer,0),(outer,check_z)]
    if end_r < outer:
        external.append((end_r,shoulder))
    external.append((end_r,half))
    internal = [(body_bore,0),(body_bore,check_z),(bore,shoulder)]
    if chamfer:
        internal.append((bore,half-chamfer))
    internal.append((entry,half))
    section = ([(r,-z) for r,z in external[:0:-1]]+external
               +internal[::-1]+[(r,-z) for r,z in internal[1:]])
    section.append(section[0])
    scripts = []
    for outer_steps,hole_steps in ((128,80),(112,96),(96,64),(144,72),(160,88),(104,104)):
        wrench = f"cyl({wrench_hole/2},{outside+2},segs={hole_steps},z0={-outer-1}) | rot(-90,0,0)"
        holes = [f"cyl({inspection_hole/2},{outer+1},segs={hole_steps},z0=0) | rot(-90,0,0) | move(0,0,{z})"
                 for z in (-check_z,check_z)]
        cuts = "".join(f" | cut({tool})" for tool in (wrench,*holes))
        scripts.append(f'units("mm")\nTurnbuckle_body = revolve({section},segs={outer_steps}){cuts}\n')
    result.update(body_form=row["form"],length_mm=length,outer_diameter_mm=outside,wall_thickness_mm=wall,
                  end_diameter_mm=end_diameter,central_bore_diameter_mm=2*body_bore,wrench_hole_diameter_mm=wrench_hole,
                  inspection_hole_diameter_mm=inspection_hole,inspection_offset_mm=offset,
                  inspection_hole_z_mm=[-check_z,check_z],thread_engagement_mm=engagement,
                  thread_major_diameter_mm=major,thread_pitch_mm=pitch,thread_minor_diameter_mm=minor,
                  thread_bore_diameter_mm=2*bore,bore_mode=bore_mode,entry_chamfer_mm=chamfer,
                  entry_countersink_angle_deg=120,negative_z_thread_hand="left",positive_z_thread_hand="right",
                  datum="Thread axis on Z with the body centred at Z = 0 mm. Inspection holes open on positive Y.",
                  representation="DIN 1478 closed turnbuckle body with wrench and inspection holes and smooth thread envelopes")
    return tuple(scripts),result


def hex_turnbuckle_body(dimensions, size, length=None, flats=None, thread_depth=None, relief_diameter=None,
                        inspection_offset=None, inspection_hole=None, bore_mode="minor"):
    size = size.strip().upper()
    row, result = sourced_row(dimensions,HEX_TURNBUCKLE_STANDARD,size)
    min_length,nominal_length,max_length = row["length_mm"]
    min_flats,max_flats = row["across_flats_mm"]
    min_hole,nominal_hole,max_hole = row["inspection_hole_mm"]
    length = nominal_length if length is None else positive_mm(length,"Body length")
    flats = max_flats if flats is None else positive_mm(flats,"Width across flats")
    hole = nominal_hole if inspection_hole is None else positive_mm(inspection_hole,"Inspection hole")
    if not min_length <= length <= max_length:
        raise ValueError(f"{size} permits a body length from {min_length:g} to {max_length:g} mm")
    if not min_flats <= flats <= max_flats:
        raise ValueError(f"{size} permits a width across flats from {min_flats:g} to {max_flats:g} mm")
    if not min_hole <= hole <= max_hole:
        raise ValueError(f"{size} permits an inspection hole from {min_hole:g} to {max_hole:g} mm")

    half,flat_r,corner = length/2,flats/2,flats/math.sqrt(3)
    engagement = row["thread_depth_typical_mm"]
    engagement = engagement if thread_depth is None else positive_mm(thread_depth,"Thread depth")
    offset = row["inspection_offset_typical_mm"]
    offset = offset if inspection_offset is None else positive_mm(inspection_offset,"Inspection offset")
    check_z = half-offset
    if not hole/2 <= check_z < half-hole/2:
        raise ValueError("Leave separate inspection holes inside both end faces")

    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    minor = major-5*math.sqrt(3)*pitch/8
    if bore_mode not in ("minor","major"):
        raise ValueError("Choose a basic minor-diameter bore or a major-diameter envelope")
    entry = major/2
    bore = (minor if bore_mode == "minor" else major)/2
    chamfer = entry-bore
    middle = []
    min_relief = row["central_relief_min_mm"]
    if min_relief is None:
        if relief_diameter is not None:
            raise ValueError("The overlapping-thread form uses a continuous bore")
        if not half < engagement <= length or offset > engagement:
            raise ValueError("The two threads must overlap and reach both inspection positions")
        form = "overlapping"
    else:
        relief_diameter = min_relief if relief_diameter is None else positive_mm(relief_diameter,"Relief diameter")
        if not min_relief <= relief_diameter < flats or not chamfer < engagement < half:
            raise ValueError("Leave a central relief, a positive hex wall and enough straight bore for the threads")
        centre_bore = relief_diameter/2
        shoulder = half-engagement
        middle = [(bore,-shoulder),(centre_bore,-shoulder),(centre_bore,shoulder),(bore,shoulder)]
        form = "recessed"

    drill = [(0,-half-pitch),(entry,-half-pitch),(entry,-half)]
    if chamfer:
        drill.append((bore,-half+chamfer))
    drill.extend(middle)
    if chamfer:
        drill.append((bore,half-chamfer))
    drill.extend(((entry,half),(entry,half+pitch),(0,half+pitch),(0,-half-pitch)))
    groove_z = -half+major
    groove_root = corner-min(.18*pitch,(corner-flat_r)/2)
    groove_half = .55*pitch
    groove = [(corner+pitch,groove_z-groove_half),(corner,groove_z-groove_half),
              (groove_root,groove_z),(corner,groove_z+groove_half),(corner+pitch,groove_z+groove_half),
              (corner+pitch,groove_z-groove_half)]
    scripts = []
    for drill_steps,hole_steps,groove_steps in ((96,80,96),(80,96,108),(112,72,84),(128,64,120),(72,112,132)):
        holes = [f"cyl({hole/2},{corner+1},segs={hole_steps},z0=0) | rot(-90,0,0) | move(0,0,{z})"
                 for z in (-check_z,check_z)]
        tools = (f"revolve({drill},segs={drill_steps})",f"revolve({groove},segs={groove_steps})",*holes)
        cuts = "".join(f" | cut({tool})" for tool in tools)
        scripts.append(f'units("mm")\nTurnbuckle_body = cyl({corner},{length},segs=6,z0={-half}){cuts}\n')
    result.update(length_mm=length,across_flats_mm=flats,across_corners_mm=2*corner,
                  thread_form=form,thread_depth_mm=engagement,central_relief_diameter_mm=relief_diameter,
                  inspection_offset_mm=offset,inspection_hole_diameter_mm=hole,inspection_hole_z_mm=[-check_z,check_z],
                  thread_major_diameter_mm=major,thread_pitch_mm=pitch,thread_minor_diameter_mm=minor,
                  bore_mode=bore_mode,thread_bore_diameter_mm=2*bore,entry_chamfer_mm=chamfer,
                  groove_z_mm=groove_z,groove_root_diameter_mm=2*groove_root,groove_width_mm=2*groove_half,
                  negative_z_thread_hand="left",positive_z_thread_hand="right",
                  datum="Thread axis on Z with the hexagon centred at Z = 0 mm. Inspection holes open on positive Y.",
                  representation=f"DIN 1479 hexagon turnbuckle body with {form} smooth thread envelopes")
    return tuple(scripts),result


def turnbuckle_stud_thread_mesh(major, pitch, length, thread_length, runout, hand):
    major_r = major/2
    shank_r = major_r-3*math.sqrt(3)*pitch/16
    root_radius = pitch/(4*math.sqrt(3))
    root_r = major_r-17*math.sqrt(3)*pitch/48
    thread_start = length-thread_length
    runout_start = thread_start-runout
    sides = 32
    angles = [(i/sides,math.cos(math.tau*i/sides),math.sin(math.tau*i/sides)) for i in range(sides)]
    runout_steps = max(1,math.ceil(runout/pitch*sides))
    thread_steps = math.ceil(thread_length/pitch*sides)
    heights = [0,runout_start]
    heights.extend(runout_start+i*runout/runout_steps for i in range(1,runout_steps))
    heights.extend(thread_start+i*thread_length/thread_steps for i in range(thread_steps+1))
    direction = 1 if hand == "right" else -1
    obj = []
    for z in heights:
        fade = min(1,max(0,(z-runout_start)/runout))
        for fraction,c,s in angles:
            phase = abs(math.remainder((z-thread_start)/pitch-direction*fraction,1))*pitch
            if phase <= pitch/16:
                radial = major_r
            elif phase <= 3*pitch/8:
                radial = major_r-math.sqrt(3)*(phase-pitch/16)
            else:
                root_offset = pitch/2-phase
                radial = root_r+root_radius-math.sqrt(root_radius**2-root_offset**2)
            radius = shank_r+fade*(radial-shank_r)
            obj.append(f"v {radius*c:.12g} {radius*s:.12g} {z:.12g}\n")
    obj.append("v 0 0 0\n")
    obj.append(f"v 0 0 {length:.12g}\n")
    last_ring = (len(heights)-1)*sides
    for start in range(0,last_ring,sides):
        for i in range(sides):
            a,b = start+i+1,start+(i+1)%sides+1
            obj.extend((f"f {a} {b} {b+sides}\n",f"f {a} {b+sides} {a+sides}\n"))
    base = last_ring+sides+1
    for i in range(sides):
        a,b = i+1,(i+1)%sides+1
        obj.extend((f"f {base} {b} {a}\n",f"f {base+1} {last_ring+a} {last_ring+b}\n"))
    return "".join(obj)


def turnbuckle_weld_stud(dimensions, size, length=None, thread_length=None, runout=None,
                         hand="right", geometry="envelope"):
    size = size.strip().upper()
    row, result = sourced_row(dimensions,TURNBUCKLE_STUD_STANDARD,size)
    min_length,nominal_length,max_length = row["length_mm"]
    min_thread,max_thread = row["thread_length_mm"]
    max_runout = row["runout_max_mm"]
    length = nominal_length if length is None else positive_mm(length,"Stud length")
    thread_length = min_thread if thread_length is None else positive_mm(thread_length,"Thread length")
    runout = max_runout if runout is None else positive_mm(runout,"Run-out length")
    if not min_length <= length <= max_length:
        raise ValueError(f"{size} permits an overall length from {min_length:g} to {max_length:g} mm")
    if not min_thread <= thread_length <= max_thread or runout > max_runout:
        raise ValueError(f"{size} permits a thread length from {min_thread:g} to {max_thread:g} mm and run-out up to {max_runout:g} mm")
    if runout+thread_length >= length:
        raise ValueError("The stud must retain a smooth weld-end shank")
    if hand not in ("left","right") or geometry not in ("envelope","helical"):
        raise ValueError("Choose left or right hand and envelope or helical geometry")

    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    shank_diameter = major-3*math.sqrt(3)*pitch/8
    root_diameter = major-17*math.sqrt(3)*pitch/24
    thread_start = length-thread_length
    mesh = None
    if geometry == "helical":
        mesh = turnbuckle_stud_thread_mesh(major,pitch,length,thread_length,runout,hand)
        script = 'units("mm")\nWeld_stud = load("profile.obj")\n'
        representation = "Rounded-root basic-profile helical thread with a blended run-out and RL end"
    else:
        radius,shank = major/2,shank_diameter/2
        section = [(0,0),(shank,0),(shank,thread_start-runout),(radius,thread_start),(radius,length),(0,length),(0,0)]
        script = f'units("mm")\nWeld_stud = revolve({section},segs=96)\n'
        representation = "Smooth nominal thread envelope with a pitch-diameter shank and RL end"

    result.update(length_mm=length,thread_length_mm=thread_length,runout_length_mm=runout,
                  thread_start_z_mm=thread_start,thread_major_diameter_mm=major,thread_pitch_mm=pitch,
                  basic_root_diameter_mm=root_diameter,shank_diameter_mm=shank_diameter,thread_hand=hand,
                  thread_geometry=geometry,thread_end_form=row["end_form"],dimension_reference_edition=dimensions["dimension_reference_edition"],
                  datum="Flat weld end at Z = 0 mm and thread end at positive Z",representation=representation)
    return script,mesh,result


def arc_stud_stock_tip(dimensions, radius, nominal_stock, tip_angle, stock_length):
    nominal_angle = dimensions["nominal_tip_angle_deg"]
    angle_tol = dimensions["tip_angle_tolerance_deg"]
    angle = nominal_angle if tip_angle is None else positive_mm(tip_angle,"Tip angle")
    if not nominal_angle-angle_tol <= angle <= nominal_angle+angle_tol:
        raise ValueError(f"The tip angle must be between {nominal_angle-angle_tol:g}° and {nominal_angle+angle_tol:g}°")
    if stock_length is not None and angle != nominal_angle:
        raise ValueError("The tabulated stock-length tolerance applies at the nominal tip angle")
    stock_length = nominal_stock if stock_length is None else positive_mm(stock_length,"Stock length")
    limit = dimensions["stock_length_tolerance_mm"]
    if not nominal_stock-limit <= stock_length <= nominal_stock+limit:
        raise ValueError(f"The nominal-angle stock length must be between {nominal_stock-limit:g} and {nominal_stock+limit:g} mm")
    nose = radius/math.tan(math.radians(angle/2))
    nominal_nose = radius/math.tan(math.radians(nominal_angle/2))
    return angle,nose,stock_length+(nose-nominal_nose)


def arc_stud_weld_collar(row, radius, collar_diameter, collar_height, upper):
    d3,h4 = row["collar_guidance_diameter_mm"],row["collar_guidance_height_mm"]
    collar = (d3 if collar_diameter is None else positive_mm(collar_diameter,"Weld collar diameter"))/2
    height = h4 if collar_height is None else positive_mm(collar_height,"Weld collar height")
    if collar <= radius or height >= upper:
        raise ValueError("The collar must extend beyond the shaft and leave room for the exposed stud")
    shoulder = min((collar-radius)/3,height/3)
    profile = [(0,0),(collar,0),(collar,height-shoulder)]
    profile.extend((collar-shoulder+shoulder*math.cos(a),height-shoulder+shoulder*math.sin(a))
                   for a in (math.pi*i/16 for i in range(1,9)))
    profile.append((radius,height))
    return profile,dict(collar_diameter_mm=2*collar,collar_height_mm=height,collar_dimensions_are_guidance=True)


def partially_threaded_arc_stud(dimensions, size, installed_length, state="after", neck_diameter=None,
                                tip_angle=None, stock_length=None, collar_diameter=None, collar_height=None, thread_length=None):
    size = size.strip().upper()
    row, result = sourced_row(dimensions,PARTIAL_ARC_STUD_STANDARD,size)
    installed_length = positive_mm(installed_length,"Installed-length designation")
    key = f"{installed_length:g}"
    if thread_length is not None:
        selection = dict(thread_length_mm=positive_mm(thread_length,"Thread length"),
                         unthreaded_plus_two_pitches_mm=None,source_url=dimensions["collar_guidance_source_url"])
    elif key in row["installed_lengths"]:
        selection = row["installed_lengths"][key]
    else:
        available = ", ".join(row["installed_lengths"])
        raise ValueError(f"{size} has installed-length designations of {available} mm. An agreed length requires --thread-length-mm")
    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    shaft = row["neck_diameter_mm"]
    deviation = row["neck_diameter_tolerance_mm"]
    neck_diameter = shaft if neck_diameter is None else positive_mm(neck_diameter,"Neck diameter")
    if not shaft-deviation <= neck_diameter <= shaft+deviation:
        raise ValueError(f"{size} permits a neck diameter from {shaft-deviation:g} to {shaft+deviation:g} mm")
    neck,thread_r = neck_diameter/2,major/2
    nominal_angle = dimensions["nominal_tip_angle_deg"]
    nominal_nose = neck/math.tan(math.radians(nominal_angle/2))
    shortening = row["stock_length_addition_mm"]
    nominal_stock = installed_length+shortening
    limit = dimensions["stock_length_tolerance_mm"]

    specified_b = selection["thread_length_mm"]
    y_plus_two_p = selection["unthreaded_plus_two_pitches_mm"]
    if specified_b is not None:
        thread_start = nominal_stock-specified_b
        runout_length = min(2*pitch,(thread_start-nominal_nose)/2)
    else:
        runout_length = 2*pitch
        thread_start = nominal_nose+y_plus_two_p

    if state == "before":
        if collar_diameter is not None or collar_height is not None:
            raise ValueError("The stock stud uses tip geometry. Select the installed state for a weld collar")
        angle,nose,top = arc_stud_stock_tip(dimensions,neck,nominal_stock,tip_angle,stock_length)
        angle_shift = nose-nominal_nose
        length_shift = 0 if stock_length is None else stock_length-nominal_stock
        start = thread_start+angle_shift+(length_shift if specified_b is not None else 0)
        profile = [(0,0),(neck,nose)]
        result.update(tip_angle_deg=angle,tip_height_mm=nose,stock_length_mm=top)
    elif state == "after":
        if tip_angle is not None or stock_length is not None:
            raise ValueError("Select the stock state to change the tip angle or stock length")
        top = installed_length
        start = thread_start-shortening
        profile,collar = arc_stud_weld_collar(row,neck,collar_diameter,collar_height,start-runout_length)
        result.update(collar)
    else:
        raise ValueError("Choose the before or after welding state")

    if start-runout_length <= profile[-1][1] or start >= top:
        raise ValueError("The tip or collar must leave a reduced neck before the threaded portion")
    profile.extend(((neck,start-runout_length),(thread_r,start),(thread_r,top),(0,top),(0,0)))
    result.update(state=state,installed_length_mm=installed_length,stock_nominal_length_at_140_mm=nominal_stock,
                  stock_length_tolerance_at_140_mm=limit,neck_diameter_mm=neck_diameter,thread_major_diameter_mm=major,
                  thread_pitch_mm=pitch,thread_length_mm=top-start,thread_start_z_mm=start,runout_length_mm=runout_length,
                  specified_thread_length_mm=specified_b,unthreaded_plus_two_pitches_mm=y_plus_two_p,
                  agreed_length_selection=thread_length is not None,
                  length_table_source_url=selection["source_url"],amendment_url=dimensions["amendment_url"],
                  datum="Tip apex or installed plate contact at Z = 0 mm, with the thread along positive Z",
                  representation=f"Type PD partially threaded arc stud in the {state}-welding configuration")
    return f'units("mm")\nArc_stud = revolve({profile},segs=96)\n',result


def fully_threaded_arc_stud(dimensions, size, installed_length, state="after", tip_angle=None, stock_length=None,
                            collar_diameter=None, collar_height=None, agreed_length=False, *,
                            standard=FULL_ARC_STUD_STANDARD, neck_diameter=None):
    size = size.strip().upper()
    row, result = sourced_row(dimensions,standard,size)
    installed_length = positive_mm(installed_length,"Installed-length designation")
    low,high = row["installed_length_range_mm"]
    if not agreed_length and not low <= installed_length <= high:
        raise ValueError(f"{size} permits an installed length of {low:g} to {high:g} mm. Use --agreed-length for a custom length")
    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    radius = major/2
    reduced = standard == VIRTUAL_FULL_ARC_STUD_STANDARD
    neck = radius
    if reduced:
        nominal_neck = row["neck_diameter_mm"]
        tolerance = row["neck_diameter_tolerance_mm"]
        neck_diameter = nominal_neck if neck_diameter is None else positive_mm(neck_diameter,"Neck diameter")
        if not nominal_neck-tolerance <= neck_diameter <= nominal_neck+tolerance:
            raise ValueError(f"{size} permits a neck diameter from {nominal_neck-tolerance:g} to {nominal_neck+tolerance:g} mm")
        neck = neck_diameter/2
        y = row["cylindrical_neck_length_mm"]
        transition = .55*pitch

    addition = row["stock_length_addition_mm"]
    nominal_stock = installed_length+addition
    if state == "before":
        if collar_diameter is not None or collar_height is not None:
            raise ValueError("The stock stud uses tip geometry. Select the installed state for a weld collar")
        angle,nose,top = arc_stud_stock_tip(dimensions,neck,nominal_stock,tip_angle,stock_length)
        profile = [(0,0),(neck,nose)]
        result.update(tip_angle_deg=angle,tip_height_mm=nose,stock_length_mm=top)
    elif state == "after":
        if tip_angle is not None or stock_length is not None:
            raise ValueError("Select the stock state to change the tip angle or stock length")
        top = installed_length
        upper = top
        if reduced:
            nominal_angle = dimensions["nominal_tip_angle_deg"]
            nose = neck/math.tan(math.radians(nominal_angle/2))-addition
            upper = nose+y
        profile,collar = arc_stud_weld_collar(row,neck,collar_diameter,collar_height,upper)
        result.update(collar)
    else:
        raise ValueError("Choose the before or after welding state")
    if reduced:
        neck_end = nose+y
        profile.extend(((neck,neck_end),(radius,neck_end+transition)))
        result.update(neck_diameter_mm=neck_diameter,cylindrical_neck_length_mm=y,
                      neck_end_z_mm=neck_end,runout_length_mm=transition)
    thread_start = profile[-1][1]
    if thread_start >= top:
        raise ValueError("The tip or collar must leave a cylindrical thread envelope")
    profile.extend(((radius,top),(0,top),(0,0)))
    form = "Type MD virtually fully threaded" if reduced else "Type FD fully threaded"
    result.update(state=state,installed_length_mm=installed_length,stock_nominal_length_at_140_mm=nominal_stock,
                  stock_length_tolerance_at_140_mm=dimensions["stock_length_tolerance_mm"],
                  thread_major_diameter_mm=major,thread_pitch_mm=pitch,thread_start_z_mm=thread_start,
                  agreed_length_selection=agreed_length,amendment_url=dimensions["amendment_url"],
                  datum="Tip apex or installed plate contact at Z = 0 mm, with the thread along positive Z",
                  representation=f"{form} arc stud in the {state}-welding configuration")
    return f'units("mm")\nArc_stud = revolve({profile},segs=96)\n',result


def reduced_shaft_arc_stud(dimensions, size, installed_length, state="after", tip_angle=None, stock_length=None,
                           collar_diameter=None, collar_height=None, agreed_length=False, neck_diameter=None,
                           shallow_ferrule=False):
    size = size.strip().upper()
    row, result = sourced_row(dimensions,REDUCED_ARC_STUD_STANDARD,size)
    installed_length = positive_mm(installed_length,"Installed-length designation")
    low,high = row["installed_length_range_mm"]
    if not agreed_length and not low <= installed_length <= high:
        raise ValueError(f"{size} permits an installed length of {low:g} to {high:g} mm. Use --agreed-length for a custom length")
    shaft,variation = row["neck_diameter_mm"],row["neck_diameter_tolerance_mm"]
    neck_diameter = shaft if neck_diameter is None else positive_mm(neck_diameter,"Reduced shaft diameter")
    if not shaft-variation <= neck_diameter <= shaft+variation:
        raise ValueError(f"{size} permits a reduced shaft diameter from {shaft-variation:g} to {shaft+variation:g} mm")
    neck = neck_diameter/2
    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    thread_r = major/2
    allowance = row["shallow_neck_plus_two_pitches_mm"] if shallow_ferrule else row["neck_plus_two_pitches_mm"]
    if allowance is None:
        raise ValueError(f"{size} has no shallow-ferrule variant in Table 6")
    transition = 2*pitch
    y = allowance-transition
    shortening = row["stock_length_addition_mm"]
    nominal_stock = installed_length+shortening

    if state == "before":
        if collar_diameter is not None or collar_height is not None:
            raise ValueError("The stock stud uses tip geometry. Select the installed state for a weld collar")
        angle,nose,top = arc_stud_stock_tip(dimensions,neck,nominal_stock,tip_angle,stock_length)
        neck_end = nose+y
        profile = [(0,0),(neck,nose)]
        result.update(tip_angle_deg=angle,tip_height_mm=nose,stock_length_mm=top)
    elif state == "after":
        if tip_angle is not None or stock_length is not None:
            raise ValueError("Select the stock state to change the tip angle or stock length")
        top = installed_length
        nominal_angle = dimensions["nominal_tip_angle_deg"]
        neck_end = neck/math.tan(math.radians(nominal_angle/2))+y-shortening
        height = row["collar_guidance_height_mm"] if collar_height is None else positive_mm(collar_height,"Weld collar height")
        blend = min(1,max(0,(height-neck_end)/transition))
        thread_at_collar = neck+blend*(thread_r-neck)
        profile,collar = arc_stud_weld_collar(row,thread_at_collar,collar_diameter,height,neck_end+transition)
        result.update(collar)
    else:
        raise ValueError("Choose the before or after welding state")

    if profile[-1][1] < neck_end:
        profile.append((neck,neck_end))
    start = neck_end+transition
    if start >= top:
        raise ValueError("The installed length must leave room for the full thread envelope")
    profile.extend(((thread_r,start),(thread_r,top),(0,top),(0,0)))
    result.update(state=state,installed_length_mm=installed_length,stock_nominal_length_at_140_mm=nominal_stock,
                  stock_length_tolerance_at_140_mm=dimensions["stock_length_tolerance_mm"],
                  neck_diameter_mm=neck_diameter,cylindrical_neck_length_mm=y,neck_end_z_mm=neck_end,
                  neck_plus_two_pitches_mm=allowance,runout_length_mm=transition,thread_major_diameter_mm=major,
                  thread_pitch_mm=pitch,thread_start_z_mm=start,thread_length_mm=top-start,
                  agreed_length_selection=agreed_length,amendment_url=dimensions["amendment_url"],
                  ferrule_designation=row["ferrule_designation"],shallow_ferrule=shallow_ferrule,
                  datum="Tip apex or installed plate contact at Z = 0 mm, with the thread along positive Z",
                  representation=f"Type RD threaded arc stud with reduced weld shaft in the {state}-welding configuration")
    return f'units("mm")\nArc_stud = revolve({profile},segs=96)\n',result


def unthreaded_arc_stud(dimensions, size, installed_length, state="after", diameter=None, tip_angle=None,
                       stock_length=None, collar_diameter=None, collar_height=None, agreed_length=False):
    row, result = sourced_row(dimensions,PLAIN_ARC_STUD_STANDARD,size)
    installed_length = positive_mm(installed_length,"Installed length")
    minimum = row["installed_length_min_mm"]
    if not agreed_length and installed_length < minimum:
        raise ValueError(f"{size} requires an installed length of at least {minimum:g} mm. Use --agreed-length for a custom length")
    nominal = row["shaft_diameter_mm"]
    tolerance = row["shaft_diameter_tolerance_mm"]
    diameter = nominal if diameter is None else positive_mm(diameter,"Shaft diameter")
    if not nominal-tolerance <= diameter <= nominal+tolerance:
        raise ValueError(f"{size} permits a shaft diameter from {nominal-tolerance:g} to {nominal+tolerance:g} mm")
    radius = diameter/2
    nominal_stock = installed_length+row["stock_length_addition_mm"]
    if state == "before":
        if collar_diameter is not None or collar_height is not None:
            raise ValueError("The stock stud uses tip geometry. Select the installed state for a weld collar")
        angle,nose,top = arc_stud_stock_tip(dimensions,radius,nominal_stock,tip_angle,stock_length)
        profile = [(0,0),(radius,nose)]
        result.update(tip_angle_deg=angle,tip_height_mm=nose,stock_length_mm=top)
    elif state == "after":
        if tip_angle is not None or stock_length is not None:
            raise ValueError("Select the stock state to change the tip angle or stock length")
        top = installed_length
        profile,collar = arc_stud_weld_collar(row,radius,collar_diameter,collar_height,top)
        result.update(collar)
    else:
        raise ValueError("Choose the before or after welding state")
    if profile[-1][1] >= top:
        raise ValueError("The tip or collar must leave a cylindrical shaft")
    profile.extend(((radius,top),(0,top),(0,0)))
    result.update(state=state,installed_length_mm=installed_length,stock_nominal_length_at_140_mm=nominal_stock,
                  stock_length_tolerance_at_140_mm=dimensions["stock_length_tolerance_mm"],
                  shaft_diameter_mm=diameter,agreed_length_selection=agreed_length,amendment_url=dimensions["amendment_url"],
                  datum="Tip apex or installed plate contact at Z = 0 mm, with the shaft along positive Z",
                  representation=f"Type UD unthreaded arc stud in the {state}-welding configuration")
    return f'units("mm")\nArc_stud = revolve({profile},segs=96)\n',result


def internally_threaded_arc_stud(dimensions, size, installed_length, state="after", diameter=None, tip_angle=None,
                                 stock_length=None, collar_diameter=None, collar_height=None, agreed_length=False,
                                 bore_mode="minor"):
    size = size.strip().upper().replace("×","x").replace("X","x")
    row, result = sourced_row(dimensions,INTERNAL_ARC_STUD_STANDARD,size)
    installed_length = positive_mm(installed_length,"Installed length")
    minimum = row["installed_length_min_mm"]
    if not agreed_length and installed_length < minimum:
        raise ValueError(f"{size} requires an installed length of at least {minimum:g} mm. Use --agreed-length for a custom length")
    nominal = row["shaft_diameter_mm"]
    tolerance = row["shaft_diameter_tolerance_mm"]
    diameter = nominal if diameter is None else positive_mm(diameter,"Shaft diameter")
    if not nominal-tolerance <= diameter <= nominal+tolerance:
        raise ValueError(f"{size} permits a shaft diameter from {nominal-tolerance:g} to {nominal+tolerance:g} mm")
    radius = diameter/2
    nominal_stock = installed_length+row["stock_length_addition_mm"]

    if state == "before":
        if collar_diameter is not None or collar_height is not None:
            raise ValueError("The stock stud uses tip geometry. Select the installed state for a weld collar")
        angle,nose,top = arc_stud_stock_tip(dimensions,radius,nominal_stock,tip_angle,stock_length)
        profile = [(0,0),(radius,nose)]
        result.update(tip_angle_deg=angle,tip_height_mm=nose,stock_length_mm=top)
    elif state == "after":
        if tip_angle is not None or stock_length is not None:
            raise ValueError("Select the stock state to change the tip angle or stock length")
        top = installed_length
        profile,collar = arc_stud_weld_collar(row,radius,collar_diameter,collar_height,top)
        result.update(collar)
    else:
        raise ValueError("Choose the before or after welding state")

    major,pitch = row["thread_major_diameter_mm"],row["thread_pitch_mm"]
    if bore_mode not in ("minor","major"):
        raise ValueError("Choose a basic minor-diameter bore or a major-diameter envelope")
    minor = major-5*math.sqrt(3)*pitch/8
    bore = (minor if bore_mode == "minor" else major)/2
    entry = major/2
    depth = row["thread_depth_plus_two_pitches_mm"]
    drill_angle = 118
    drill_end = top-depth-bore/math.tan(math.radians(drill_angle/2))
    chamfer = entry-bore
    if drill_end <= profile[-1][1] or entry >= radius:
        raise ValueError("The blind hole must leave enough material above the weld tip or collar")
    profile.extend(((radius,top),(entry,top)))
    if chamfer:
        profile.append((bore,top-chamfer))
    profile.extend(((bore,top-depth),(0,drill_end),(0,0)))
    result.update(state=state,installed_length_mm=installed_length,stock_nominal_length_at_140_mm=nominal_stock,
                  stock_length_tolerance_at_140_mm=dimensions["stock_length_tolerance_mm"],shaft_diameter_mm=diameter,
                  thread_major_diameter_mm=major,thread_pitch_mm=pitch,thread_depth_mm=depth-2*pitch,
                  thread_depth_plus_two_pitches_mm=depth,blind_bore_diameter_mm=2*bore,bore_mode=bore_mode,
                  drill_tip_angle_deg=drill_angle,drill_end_z_mm=drill_end,thread_entry_chamfer_mm=chamfer,
                  agreed_length_selection=agreed_length,amendment_url=dimensions["amendment_url"],
                  datum="Tip apex or installed plate contact at Z = 0 mm, with the blind bore at positive Z",
                  representation=f"Type ID arc stud with a smooth blind thread envelope in the {state}-welding configuration")
    return f'units("mm")\nArc_stud = revolve({profile},segs=96)\n',result


def thimble_tail_point(t, radius, drop, tangent_slope):
    if t >= 1:
        x = -(t-1)*tangent_slope
        dx = -tangent_slope
    else:
        x = radius*(1-3*t*t+2*t*t*t)+tangent_slope*t*t*(1-t)
        dx = radius*(-6*t+6*t*t)+tangent_slope*(2*t-3*t*t)
    tangent = math.hypot(drop,dx)
    return x,-drop*t,drop/tangent,dx/tangent


def thimble_shell_mesh(radius, drop, slope, gap, section):
    def tail_point(t,u,v):
        x,z,nx,nz = thimble_tail_point(t,radius,drop,slope)
        return x+u*nx,v,z+u*nz

    end_parameters = []
    for u,v in section:
        lo,hi = 0,1+(u+gap/2)/slope
        for _ in range(50):
            mid = (lo+hi)/2
            if tail_point(mid,u,v)[0] > gap/2:
                lo = mid
            else:
                hi = mid
        end_parameters.append((lo+hi)/2)
    tail = [
        [tail_point(t*i/48,u,v) for t,(u,v) in zip(end_parameters,section,strict=True)]
        for i in range(48,0,-1)
    ]
    # Set the two planar seam faces exactly after solving the tail intersections.
    tail[0] = [(gap/2,y,z) for _,y,z in tail[0]]
    arc = [[((radius+u)*math.cos(a),v,(radius+u)*math.sin(a)) for u,v in section]
           for a in (math.pi*i/64 for i in range(65))]
    opposite = [[(-x,y,z) for x,y,z in ring] for ring in reversed(tail)]
    stations = tail+arc+opposite
    bottom = min(z for rings in stations for _,_,z in rings)
    width = len(section)
    obj = [f"v {x:.15g} {y:.15g} {z:.15g}\n"
           for ring in stations for x,y,z in ring]
    obj.append("f "+" ".join(str(i) for i in range(width,0,-1))+"\n")
    for start in range(0,(len(stations)-1)*width,width):
        for i in range(width):
            a,b = start+i+1,start+(i+1)%width+1
            obj.extend((f"f {a} {b} {b+width}\n",f"f {a} {b+width} {a+width}\n"))
    start = (len(stations)-1)*width
    obj.append("f "+" ".join(str(start+i) for i in range(1,width+1))+"\n")
    return "".join(obj),bottom


def formed_wire_rope_thimble(dimensions, size, eye_width=None, eye_length=None, angle=42, groove_width=None,
                             groove_depth=None, wall=None, gap=None, end="pointed", trim=None):
    if dimensions["standard"] != WIRE_ROPE_THIMBLE_STANDARD:
        raise ValueError(f"Expected dimension data for {WIRE_ROPE_THIMBLE_STANDARD}")
    rope = positive_mm(float(size),"Nominal rope diameter")
    low,high = dimensions["rope_diameter_range_mm"]
    if not low <= rope <= high:
        raise ValueError(f"The nominal rope diameter must be between {low:g} and {high:g} mm")
    width = 3*rope if eye_width is None else positive_mm(eye_width,"Eye width")
    length = 1.75*width if eye_length is None else positive_mm(eye_length,"Eye length")
    minimum,maximum = dimensions["eye_width_to_rope_diameter_range"]
    if not minimum*rope <= width <= maximum*rope:
        raise ValueError(f"The eye width must be between {minimum:g} and {maximum:g} times the rope diameter")
    minimum,maximum = dimensions["eye_length_to_width_range"]
    if not minimum*width <= length <= maximum*width:
        raise ValueError(f"The eye length must be between {minimum:g} and {maximum:g} times the eye width")
    angle = positive_number(angle,"Included eye angle in degrees")
    if angle > dimensions["included_angle_max_deg"]:
        raise ValueError("The included eye angle must not exceed the Figure 1 limit")
    min_groove_width = dimensions["groove_width_to_rope_diameter_minimum"]*rope
    min_groove_depth = dimensions["groove_depth_to_rope_diameter_minimum"]*rope
    groove_width = min_groove_width if groove_width is None else positive_mm(groove_width,"Groove width")
    groove_depth = min_groove_depth if groove_depth is None else positive_mm(groove_depth,"Groove depth")
    if groove_width < min_groove_width or groove_depth < min_groove_depth:
        raise ValueError("The groove width and depth must reach the Figure 1 minima")
    wall = .18*rope if wall is None else positive_mm(wall,"Wall thickness")
    gap = .06*rope if gap is None else positive_mm(gap,"Joint gap")

    radius = width/2
    drop = length-radius
    slope = drop*math.tan(math.radians(angle/2))
    peak = wall+groove_depth
    if gap >= width or slope <= 0 or peak*max(0,6*radius-4*slope,2*slope-6*radius) >= drop**2:
        raise ValueError("The joint gap and groove section must fit the selected tapered eye")
    section_angles = [math.pi*i/32-math.pi/2 for i in range(33)]
    outer = [(peak*(1-math.cos(a)),(groove_width/2+wall)*math.sin(a)) for a in section_angles]
    inner = [(wall+groove_depth*(1-math.cos(a)),groove_width/2*math.sin(a)) for a in reversed(section_angles)]
    mesh,bottom = thimble_shell_mesh(radius,drop,slope,gap,outer+inner)
    script = 'units("mm")\nThimble = load("profile.obj")'
    if end == "truncated":
        trim = .66*rope if trim is None else positive_mm(trim,"Truncation below the virtual apex")
        cut_z = -drop-trim
        if cut_z <= bottom:
            raise ValueError("The truncation plane must intersect the pointed end")
        extent = 2*(width+2*peak+groove_width)
        script += f' | cut(box({extent},{extent},{cut_z-bottom+rope},z0={bottom-rope}))'
        bottom = cut_z
    elif end != "pointed" or trim is not None:
        raise ValueError("Use the truncation dimension with the truncated end")
    result = dict(standard=WIRE_ROPE_THIMBLE_STANDARD,size=f"{rope:g}",source="EN 13411-1 Figure 1",
                  source_url=dimensions["figure_url"],rope_diameter_mm=rope,eye_width_mm=width,eye_length_mm=length,
                  included_eye_angle_deg=angle,groove_width_mm=groove_width,groove_depth_mm=groove_depth,
                  wall_thickness_mm=wall,joint_gap_mm=gap,end_form=end,truncation_below_virtual_apex_mm=trim,
                  virtual_apex_z_mm=-drop,overall_height_mm=radius+peak-bottom,
                  datum="Eye width on X, groove width on Y, and inner crown equator at Z = 0 mm",
                  representation=f"Formed open-joint wire-rope thimble with a {end} end and a U-shaped groove")
    return script+'\n',mesh,result


def solid_thimble_outline(radius, drop, heel, depth):
    taper = radius-heel/2

    def flank(t):
        tangent = 2*taper*t
        scale = depth/math.hypot(drop,tangent)
        return radius-taper*t*t-drop*scale,-drop*t+tangent*scale

    # Intersect the inward offset with the same heel plane at every depth.
    low,high = 1,1+depth/drop
    for _ in range(40):
        middle = (low+high)/2
        if flank(middle)[1] > -drop:
            low = middle
        else:
            high = middle
    limit = (low+high)/2
    tip = flank(limit)[0]
    flank_points = [(tip,-drop)] + [flank(limit*i/48) for i in range(47,0,-1)]
    crown = [((radius-depth)*math.cos(math.pi*i/96),(radius-depth)*math.sin(math.pi*i/96))
             for i in range(97)]
    heel_edge = [(tip*(2*i/16-1),-drop) for i in range(1,16)]
    return flank_points+crown+[(-x,z) for x,z in reversed(flank_points)]+heel_edge


def solid_thimble_mesh(radius, drop, heel, bore, body_width, groove_width, groove_depth):
    baseline = solid_thimble_outline(radius,drop,heel,0)
    root = solid_thimble_outline(radius,drop,heel,groove_depth)
    if root[0][0] <= 0:
        raise ValueError("The bottom must leave room for both groove exits")
    for (x,z),(next_x,next_z) in zip(root,root[1:]+root[:1],strict=True):
        dx,dz = next_x-x,next_z-z
        t = min(1,max(0,-(x*dx+z*dz)/(dx*dx+dz*dz)))
        if math.hypot(x+t*dx,z+t*dz) <= bore:
            raise ValueError("The bore must leave material below the groove")
    directions = [math.atan2(z,x) for x,z in baseline]
    # Use a constant circular pin bore while the outer perimeter follows the groove.
    pin_ring = [(bore*math.cos(a),bore*math.sin(a)) for a in directions]
    angles = [math.pi*i/32-math.pi/2 for i in range(33)]
    section = [(-body_width/2,0), *[(groove_width/2*math.sin(a),groove_depth*math.cos(a)) for a in angles],
               (body_width/2,0)]
    vertices = []
    for y,depth in section:
        outline = solid_thimble_outline(radius,drop,heel,depth)
        vertices.extend(f"v {x:.15g} {y:.15g} {z:.15g}\n" for x,z in outline)
    sides = len(baseline)
    first_pin = len(vertices)
    second_pin = first_pin+sides
    last_outline = first_pin-sides
    for y in (-body_width/2,body_width/2):
        vertices.extend(f"v {x:.15g} {y:.15g} {z:.15g}\n" for x,z in pin_ring)
    faces = []

    def quad(a,b,c,d):
        faces.extend((f"f {a+1} {b+1} {c+1}\n",f"f {a+1} {c+1} {d+1}\n"))

    for j in range(sides):
        k = (j+1)%sides
        for start in range(0,last_outline,sides):
            quad(start+j,start+j+sides,start+k+sides,start+k)
        quad(j,k,first_pin+k,first_pin+j)
        quad(first_pin+j,first_pin+k,second_pin+k,second_pin+j)
        quad(last_outline+j,second_pin+j,second_pin+k,last_outline+k)
    return "".join(vertices+faces)


def solid_wire_rope_thimble(dimensions, size, width=None, length=None, groove_width=None, groove_depth=None,
                            bore=None, body_width=None, heel=None, rotation_resistant=False):
    if dimensions["standard"] != SOLID_THIMBLE_STANDARD:
        raise ValueError(f"Expected dimension data for {SOLID_THIMBLE_STANDARD}")
    rope = positive_mm(float(size),"Nominal rope diameter")
    width = 3.2*rope if width is None else positive_mm(width,"Outside width")
    length = 2.1*width if length is None else positive_mm(length,"Outside length")
    low,high = dimensions["outside_width_to_rope_diameter_range"]
    if rotation_resistant:
        low = dimensions["rotation_resistant_width_to_rope_diameter_guidance"]
    # Allow for rounding when a caller derives an exact limit from another dimension.
    ratio_tolerance = 1e-12
    if not low-ratio_tolerance <= width/rope <= high+ratio_tolerance:
        raise ValueError(f"Outside width must be {low:g} to {high:g} times the rope diameter")
    low,high = dimensions["outside_length_to_width_range"]
    if not low-ratio_tolerance <= length/width <= high+ratio_tolerance:
        raise ValueError(f"Outside length must be {low:g} to {high:g} times the outside width")
    min_width = dimensions["ferrule_groove_width_to_rope_diameter_minimum"]
    min_depth = dimensions["groove_depth_to_rope_diameter_minimum"]
    groove_width = 1.1*rope if groove_width is None else positive_mm(groove_width,"Groove width")
    groove_depth = .45*rope if groove_depth is None else positive_mm(groove_depth,"Groove depth")
    if groove_width/rope < min_width-ratio_tolerance or groove_depth/rope < min_depth-ratio_tolerance:
        raise ValueError("Groove dimensions must reach the Figure A.1 ferrule-secured minima")
    bore = 1.25*rope if bore is None else positive_mm(bore,"Pin bore diameter")
    body_width = groove_width+.28*rope if body_width is None else positive_mm(body_width,"Body width")
    heel = 1.25*rope if heel is None else positive_mm(heel,"Heel width")
    if body_width <= groove_width or heel >= width or groove_depth >= width/2:
        raise ValueError("The groove and heel must fit inside the body")
    mesh = solid_thimble_mesh(width/2,length-width/2,heel,bore/2,body_width,groove_width,groove_depth)
    result = dict(standard=SOLID_THIMBLE_STANDARD,size=f"{rope:g}",source="EN 13411-9 Figure A.1",
                  source_url=dimensions["figure_url"],rope_diameter_mm=rope,outside_width_mm=width,
                  outside_length_mm=length,groove_width_mm=groove_width,groove_depth_mm=groove_depth,
                  pin_bore_diameter_mm=bore,body_width_mm=body_width,heel_width_mm=heel,
                  rotation_resistant_rope=rotation_resistant,datum="Pin axis along Y through X = Z = 0 mm",
                  representation="Solid thimble with an open peripheral U-groove and a round pin bore")
    return 'units("mm")\nThimble = load("profile.obj")\n',mesh,result


def oval_wire_rope_ferrule(dimensions, size, length=None, bore_minor=None, bore_major=None, wall=None):
    if dimensions["standard"] != OVAL_WIRE_ROPE_FERRULE_STANDARD:
        raise ValueError(f"Expected dimension data for {OVAL_WIRE_ROPE_FERRULE_STANDARD}")
    size = size.replace(",",".")
    if size not in dimensions["sizes"]:
        raise ValueError(f"Unsupported ferrule size: {size}")
    row = dimensions["sizes"][size]

    def actual(value, label, nominal, deviation):
        baseline = row[nominal]
        value = baseline if value is None else positive_mm(value,label)
        lower,upper = (baseline+offset for offset in row[deviation])
        if not lower-1e-10 <= value <= upper+1e-10:
            raise ValueError(f"{label} must be {lower:g} to {upper:g} mm for size {size}")
        return value

    length = actual(length,"Blank length","length_mm","length_deviation_mm")
    minor = actual(bore_minor,"Minor bore","bore_minor_mm","bore_minor_deviation_mm")
    major = actual(bore_major,"Major bore","bore_major_mm","bore_major_deviation_mm")
    wall = actual(wall,"Wall thickness","wall_mm","average_wall_deviation_mm")
    half_run = (major-minor)/2
    outlines = [capsule_outline((-half_run,0),(half_run,0),r) for r in (minor/2+wall,minor/2)]
    vertices = [f"v {x:.15g} {y:.15g} {z:.15g}\n" for z in (0,length) for section in outlines for x,y in section]
    mesh = "".join(vertices+annular_ring_faces(2,len(outlines[0])))
    result = dict(standard=OVAL_WIRE_ROPE_FERRULE_STANDARD,size=size,source=dimensions["source"],
                  source_url=dimensions["table_url"],bore_minor_mm=minor,bore_major_mm=major,wall_mm=wall,
                  outside_minor_mm=minor+2*wall,outside_major_mm=major+2*wall,length_mm=length,
                  datum="Major and minor bore axes along X and Y, blank length along Z from 0 mm",
                  representation="Unpressed seamless oval aluminium ferrule blank, common to Types A and B")
    return 'units("mm")\nFerrule = load("profile.obj")\n',mesh,result


def wire_rope_grip_bridge(row):
    length,width,height = (row[k] for k in ("bridge_length_mm","bridge_width_mm","bridge_height_mm"))
    saddle,ridge,bottom = (row[k] for k in ("saddle_radius_mm","ridge_radius_mm","saddle_bottom_mm"))
    plan_radius = row["bridge_plan_radius_mm"]
    centre_x = length/2-plan_radius
    plan = capsule_outline((-centre_x,0),(centre_x,0),plan_radius)
    valley_z,ridge_z = bottom+saddle,height-ridge
    draft = math.radians(15)
    ridge_x = (saddle+ridge)/math.cos(draft)+(ridge_z-valley_z)*math.tan(draft)
    valley = [(saddle*math.sin(a),valley_z-saddle*math.cos(a))
              for a in ((math.pi/2-draft)*i/16 for i in range(-16,17))]
    angles = [math.pi-draft-(math.pi/2-draft)*i/12 for i in range(12)]
    angles += [math.pi/2-math.radians(35)*i/12 for i in range(13)]
    peak = [(ridge_x+ridge*math.cos(a),ridge_z+ridge*math.sin(a)) for a in angles]
    runout = (length/2+1,max(.25*bottom,peak[-1][1]-(length/2+1-peak[-1][0])*math.tan(math.radians(55))))
    right = peak+[runout]
    profile = [(-runout[0],0),(runout[0],0)]+list(reversed(right))+list(reversed(valley))+[(-x,z) for x,z in right]
    # Keep a transverse passage above the central web, with bearing lands on both sides.
    passage_depth = .57*(height-bottom)
    passage_radius = .34*width
    relief_top = height+.09*bottom
    passage = [(0,relief_top-passage_depth)]
    for angle in (math.pi*i/32 for i in range(1,17)):
        passage.append((passage_radius*math.sin(angle),relief_top-passage_depth*math.cos(angle)))
    tool_profile = [(-y,z) for y,z in reversed(passage[1:])]+passage+[(passage_radius,relief_top+1),(-passage_radius,relief_top+1)]
    return (
        f"extrude2d({plan},-1,{height+1})"
        f" | intersect(extrude2d({profile},{-width},{width}) | rot(90,0,0))"
        f" | cut(extrude2d({tool_profile},{-length},{length}) | rot(90,0,90))"
    )


def wire_rope_grip_design_1(dimensions, size, bridge_base=None):
    row,result = sourced_row(dimensions,WIRE_ROPE_GRIP_DESIGN_1_STANDARD,size.replace(",","."))
    spacing = row["leg_spacing_mm"]/2
    diameter = float(row["thread_designation"][1:])
    radius = diameter/2
    crown_z = row["bolt_height_mm"]-spacing-radius
    thread_length = row["thread_length_mm"]
    bridge_height = row["bridge_height_mm"]
    nut_height = row["nut_height_mm"]
    drill_radius = row["bridge_hole_mm"]/2
    clear_rise = math.sqrt((spacing-radius)**2-(spacing-drill_radius)**2)
    nut_base_min = nut_height
    bridge_base_max = min(thread_length,crown_z+.98*clear_rise-bridge_height)
    if bridge_base_max < nut_base_min:
        raise ValueError("The bridge and nuts must clear the U-bolt bend")
    bridge_base = (nut_base_min+bridge_base_max)/2 if bridge_base is None else positive_mm(bridge_base,"Bridge base")
    if not nut_base_min <= bridge_base <= bridge_base_max:
        raise ValueError(f"Bridge base must be {nut_base_min:g} to {bridge_base_max:g} mm above the leg tips")
    arc = [(spacing*math.cos(a),crown_z+spacing*math.sin(a),math.cos(a),math.sin(a))
           for a in (math.pi*i/64 for i in range(64,-1,-1))]
    left = [(-spacing,z,-1,0) for z in (0,thread_length)]
    right = [(spacing,z,1,0) for z in (thread_length,0)]
    mesh = shackle_arm_mesh(left+arc+right,radius)
    bridge = wire_rope_grip_bridge(row)
    for x in (-spacing,spacing):
        bridge += f" | cut(cyl({drill_radius},{bridge_height+2},segs=64,z0=-1) | move({x},0,0))"
    collar_radius = row["nut_collar_diameter_mm"]/2
    collar_height = row["nut_collar_height_mm"]
    flats = row["nut_flats_mm"]
    corner = flats/math.sqrt(3)
    # On the assembly the collar faces the bridge, with the nut hex below it.
    hex_height = nut_height-collar_height
    bevel_size = .21*(corner-flats/2)
    bevel_profile = [(corner-bevel_size,0),(corner+1,bevel_size+1),(corner+1,nut_height)]
    nut = (
        f"cyl({corner},{hex_height+.1},segs=6,z0=0) | intersect(revolve({bevel_profile},segs=96))"
        f" | union(cyl({collar_radius},{collar_height},segs=64,z0={hex_height}))"
        f" | cut(cyl({radius},{nut_height+2},segs=48,z0=-1))"
    )
    script = (
        'units("mm")\nU_Bolt = load("profile.obj")\n'
        f'Bridge = {bridge} | move(0,0,{bridge_base})\n'
        f'Nut_Left = {nut} | move({-spacing},0,{bridge_base-nut_height})\n'
        f'Nut_Right = {nut} | move({spacing},0,{bridge_base-nut_height})\n'
    )
    result.update(row,source_url=dimensions["table_url"],bolt_diameter_mm=diameter,bridge_base_mm=bridge_base,
                  bridge_base_range_mm=[nut_base_min,bridge_base_max],
                  axial_opening_mm=row["bolt_height_mm"]-diameter-bridge_base-row["saddle_bottom_mm"],
                  datum="Leg tips at Z = 0 mm, rope axis along Y and U-bolt lying in the XZ plane",
                  representation="U-bolt grip assembly with smooth thread envelopes, saddle bridge and two collar nuts")
    return script,mesh,result


def tube_clamp_saddle(bore, depth, rib_count, relief):
    if not rib_count:
        return f"cyl({bore},{depth+2},segs=64,z0={-depth/2-1})"
    pitch = depth/rib_count
    land = .44*pitch
    transition = .12*pitch
    groove = bore+relief
    profile = [(groove,-depth/2-1)]
    for i in range(rib_count):
        centre = -depth/2+(i+.5)*pitch
        start,end = centre-land/2,centre+land/2
        profile.extend(((groove,start-transition),(bore,start),(bore,end),(groove,end+transition)))
    profile.append((groove,depth/2+1))
    return f"revolve({profile},segs=64)"


def tube_clamp_body(dimensions, size, surface="profiled", mounting_bore=None, *,
                    standard=STANDARD_TUBE_CLAMP_BODY_STANDARD, second_diameter=None):
    if dimensions["standard"] != standard:
        raise ValueError(f"Expected dimension data for {standard}")
    designation = size.lower().replace("×","x").replace(",",".").split("x")
    if len(designation) != 2 or designation[0] not in dimensions["sizes"]:
        raise ValueError("Use a clamp group and tube diameter separated by x, such as 3x20")
    group,diameter = designation
    diameter = positive_mm(float(diameter),"Tube outside diameter")
    row = dimensions["sizes"][group]
    profiled = surface == "profiled"
    height = row["profiled_height_mm" if profiled else "smooth_height_mm"]
    if diameter not in row["diameters_mm"] or height is None or (not profiled and diameter in row["profiled_only_mm"]):
        raise ValueError(f"Tube diameter {diameter:g} mm is unavailable in group {group} with this surface")
    width,depth = row["length_mm"],row["depth_mm"]
    split = row["gap_mm"] if profiled else 0
    twin = standard == TWIN_TUBE_CLAMP_BODY_STANDARD
    if twin:
        second_diameter = diameter if second_diameter is None else positive_mm(second_diameter,"Second tube diameter")
        if second_diameter not in row["diameters_mm"]:
            raise ValueError(f"Second tube diameter {second_diameter:g} mm is unavailable in group {group}")
        spacing = row["tube_axis_spacing_mm"]
        tube_x = -spacing/2
        saddles = [(tube_x,diameter),(spacing/2,second_diameter)]
        bolts = [0]
    else:
        spacing = row["bolt_offset_or_spacing_mm"]
        tube_x = 10-width/2 if group == "0" else 0
        saddles = [(tube_x,diameter)]
        bolts = [width/2-spacing] if group == "0" else [-spacing/2,spacing/2]
    default_mounting_bore = row.get("mounting_bore_mm",6.6)
    mounting_bore = default_mounting_bore if mounting_bore is None else positive_mm(mounting_bore,"Mounting bore")
    seat = max(mounting_bore/2+.5,4.75*default_mounting_bore/6.6)
    recess = min(3.6*default_mounting_bore/6.6,(height-split)/4)
    if mounting_bore >= default_mounting_bore+3.4 or 2*seat >= width-2*max(abs(x) for x in bolts):
        raise ValueError("The mounting bore and seat must leave material at the clamp edge")
    outline = rounded_rectangle(width,depth,1)
    rib_count,relief = 0,0
    if profiled:
        rib_count = 5
        # Limit the relief near the mounting bores while retaining a round saddle at the rib crests.
        web = min(abs(x-centre)-d/2 for centre,d in saddles for x in bolts)-mounting_bore/2
        relief = min(.6,max(.12,web/2))
    script = f'Upper = extrude2d({outline},{split/2},{height/2})'
    for centre,d in saddles:
        cutter = tube_clamp_saddle(d/2,depth,rib_count,relief)
        script += f' | cut({cutter} | rot(0,0,2.4) | rot(90,0,0) | move({centre},0,0))'
    for x in bolts:
        # Counterbores face outwards. Keep the unthreaded passage full depth.
        script += (
            f' | cut(cyl({mounting_bore/2},{height/2+2},segs=48,z0=-1) | move({x},0,0))'
            f' | cut(cyl({seat},{recess+1},segs=48,z0={height/2-recess}) | move({x},0,0))'
        )
    heavy = standard == HEAVY_TUBE_CLAMP_BODY_STANDARD
    series = {HEAVY_TUBE_CLAMP_BODY_STANDARD:"Heavy-series",TWIN_TUBE_CLAMP_BODY_STANDARD:"Twin-series"}.get(
        standard,"Standard-series",
    )
    source_key = "profiled_source_url" if profiled else "smooth_source_url"
    if heavy and profiled and int(group) >= 5:
        source_key = "profiled_large_source_url"
    result = dict(standard=standard,size=f"{group}x{diameter:g}",group=group,
                  source=dimensions["geometry_source"],source_url=dimensions[source_key],
                  tube_outside_diameter_mm=diameter,tube_axis_x_mm=tube_x,body_length_mm=width,body_depth_mm=depth,
                  overall_height_mm=height,split_gap_mm=split,mount_axis_x_mm=bolts,mounting_bore_mm=mounting_bore,
                  counterbore_mm=2*seat,counterbore_depth_mm=recess,rib_count=rib_count,rib_relief_mm=relief,
                  datum="Tube along Y at Z = 0 mm and mounting bores parallel to Z",
                  representation=f"{series} tube clamp body pair with a {surface} saddle and nominal mounting seats")
    if twin:
        result.update(second_tube_outside_diameter_mm=second_diameter,second_tube_axis_x_mm=spacing/2,
                      tube_axis_spacing_mm=spacing)
    return f'units("mm")\n{script}\nLower = Upper | rot(180,0,0)\n',result


def hose_clamp_band(radius, width, thickness, tail_angle, start_angle):
    turn = math.tau+tail_angle
    lead = min(.55,4*thickness/radius)
    step_count = math.ceil(math.degrees(turn)/2)
    # Raise the returning end before it crosses the fixed end of the band.
    stations = sorted({turn*i/step_count for i in range(step_count+1)}|{math.tau-lead,math.tau})
    section = ((0,-width/2),(thickness,-width/2),(thickness,width/2),(0,width/2))
    vertices = []
    for angle in stations:
        t = min(1,max(0,(angle-math.tau+lead)/lead))
        inner = radius+1.12*thickness*t*t*(3-2*t)
        c,s = math.cos(start_angle+angle),math.sin(start_angle+angle)
        vertices.extend(f"v {(inner+dr)*c:.15g} {(inner+dr)*s:.15g} {z:.15g}\n" for dr,z in section)
    faces = ["f 1 2 3 4\n"]
    for start in range(0,len(vertices)-4,4):
        for i in range(4):
            a,b = start+i+1,start+(i+1)%4+1
            faces.extend((f"f {a} {b+4} {b}\n",f"f {a} {a+4} {b+4}\n"))
    end = len(vertices)
    faces.append(f"f {end} {end-1} {end-2} {end-3}\n")
    return "".join(vertices+faces)


def worm_hose_clamp(dimensions, size, diameter=None, thickness=None, flats=None):
    size = size.lower().replace("×","x").replace("–","-").replace(",",".")
    row,result = sourced_row(dimensions,WORM_HOSE_CLAMP_STANDARD,size)
    d_min,d_max = row["diameter_range_mm"]
    diameter = (d_min+d_max)/2 if diameter is None else positive_mm(diameter,"Installed inner diameter")
    if not d_min <= diameter <= d_max:
        raise ValueError(f"Installed inner diameter must be {d_min:g} to {d_max:g} mm")
    low,high = row["band_thickness_range_mm"]
    thickness = (low+high)/2 if thickness is None else positive_mm(thickness,"Band thickness")
    if not low <= thickness <= high:
        raise ValueError(f"Band thickness must be {low:g} to {high:g} mm")
    options = row["head_flats_mm"]
    flats = options[-1] if flats is None else positive_mm(flats,"Screw width across flats")
    if flats not in options:
        raise ValueError(f"Choose a screw width across flats from {', '.join(map(str,options))} mm")
    radius = diameter/2
    width = row["band_width_mm"]
    housing_width,housing_height = (row[k] for k in ("housing_width_max_mm","housing_height_max_mm"))
    housing_length = width+7
    head_length = row["screw_extension_mm"]
    shoulder = row["unthreaded_clearance_min_mm"]
    housing_half = housing_length/2
    worm_radius = min(.26*housing_height,.43*flats)
    worm_axis = radius+.6*housing_height
    start = math.pi/2-math.atan2(.32*housing_length,radius)
    free_tail = math.pi*(d_max-diameter)+.55*housing_length
    tail_angle = free_tail/(radius+1.62*thickness)
    mesh = hose_clamp_band(radius,width,thickness,tail_angle,start)
    end_outer = housing_width/2
    outline = rounded_rectangle(housing_width,housing_height,min(1.05,end_outer/3))
    rotate_housing = " | rot(0,90,0)"
    housing = (
        f"extrude2d({outline},{-housing_half},{housing_half}){rotate_housing} | move(0,{radius+housing_height/2},0)"
        f" | cut(cyl({worm_radius+.25},{housing_length+2},segs=64,z0={-housing_half-1})"
        f"{rotate_housing} | move(0,{worm_axis},0))"
        f" | cut(box({housing_length+2},{5*thickness},{width+.35},z0={-(width+.35)/2})"
        f" | move(0,{radius+thickness},0))"
    )
    corner = flats/math.sqrt(3)
    hex_length = head_length-shoulder
    screw_length = housing_length+head_length-.7
    screw = (
        f"cyl({corner},{hex_length+.12},segs=6,z0=0) | union("
        f"revolve({[(worm_radius+.22,hex_length),(worm_radius+.22,head_length),(worm_radius,screw_length)]},segs=64))"
    )
    if row["slot_width_mm"] is not None:
        slot_width,slot_depth = (row[k] for k in ("slot_width_mm","slot_depth_mm"))
        screw += f" | cut(box({2*corner+.2},{slot_width},{slot_depth+.3},z0=-.3))"
    script = (
        'units("mm")\nBand = load("profile.obj")\n'
        f'Worm_Housing = {housing}\n'
        f'Worm_Screw = {screw} | rot(0,90,0) | move({-housing_half-head_length},{worm_axis},0)\n'
    )
    result.update(row,source_url=dimensions["table_url"],installed_diameter_mm=diameter,
                  band_thickness_mm=thickness,screw_flats_mm=flats,tail_overlap_mm=free_tail,
                  housing_length_mm=housing_length,screw_axis_y_mm=worm_axis,
                  datum="Hose bore along Z, screw along X above the band",
                  representation="Worm-drive hose clamp with an overlapping plain band and a distinct screw envelope")
    return script,mesh,result


def structural_bolt_assembly(dimensions, size, length, grip, standard):
    row, _ = sourced_row(dimensions, standard, size)
    script, result = headed_fastener(dimensions, size, length, standard)
    diameter = result["diameter_mm"]
    nut_flats = positive_mm(row["nut_flats_mm"], "Nut width across flats")
    nut_height = positive_mm(row["nut_height_mm"], "Nut height")
    washer_id = positive_mm(row["washer_bore_mm"], "Washer bore")
    washer_od = positive_mm(row["washer_diameter_mm"], "Washer diameter")
    washer_h = positive_mm(row["washer_thickness_mm"], "Washer thickness")
    c = positive_mm(row["washer_inner_chamfer_mm"], "Washer inner chamfer")
    e = positive_mm(row["washer_outer_chamfer_mm"], "Washer outer chamfer")
    clamp = grip + 2 * washer_h
    if "grip_range_mm" in row:
        grip_low, grip_high = row["grip_range_mm"][f"{length:g}"]
        if not grip_low <= grip <= grip_high:
            raise ValueError(f"Grip with two washers must be {grip_low:g} to {grip_high:g} mm")
        result["grip_range_mm"] = [grip_low, grip_high]
    low, high = row["clamp_range_mm"][f"{length:g}"]
    if not low <= clamp <= high or clamp + nut_height >= length:
        raise ValueError(f"Grip must leave a clamping length of {low:g} to {high:g} mm plus the specified nut")
    if not diameter < washer_id < washer_od or nut_flats <= diameter:
        raise ValueError("The washers and nut must clear the bolt centerline")
    if washer_id / 2 + c >= washer_od / 2 - e or max(c, e) >= washer_h:
        raise ValueError("The washer chamfers must leave a bearing face")
    outer = [(washer_od / 2 - e, 0), (washer_od / 2, e), (washer_od / 2, washer_h)]
    inner = [(washer_id / 2 + c, 0), (washer_id / 2, c), (washer_id / 2, washer_h + 1)]
    tool = [(washer_id / 2 + c, -1), *inner]
    nut_base = clamp
    hex_height = nut_height
    bearing = ""
    system = "HV"
    if standard == HR_ASSEMBLY_STANDARD:
        system = "HR"
        bearing_diameter = positive_mm(row["nut_bearing_diameter_mm"], "Nut bearing diameter")
        bearing_height = positive_mm(row["nut_bearing_height_mm"], "Nut bearing height")
        if not diameter < bearing_diameter <= nut_flats or bearing_height >= nut_height:
            raise ValueError("The HR bearing face must fit inside the hex nut")
        nut_base += bearing_height
        hex_height -= bearing_height
        overlap = min(bearing_height, hex_height) / 2
        bearing = f" | union(cyl({bearing_diameter / 2}, {bearing_height + overlap}, segs=64, z0={clamp}))"
        result.update(nut_bearing_diameter_mm=bearing_diameter, nut_bearing_height_mm=bearing_height)
    script += (
        f"head_washer = revolve({outer}, segs=64) | cut(revolve({tool}, segs=64))\n"
        f"nut_washer = head_washer | rot(180,0,0) | move(0,0,{clamp})\n"
        f"nut = cyl({nut_flats / math.sqrt(3)}, {hex_height}, segs=6, z0={nut_base}){bearing}"
        f" | cut(cyl({diameter / 2}, {nut_height + 2}, segs=64, z0={clamp - 1}))\n"
    )
    result.update(grip_mm=grip, clamp_mm=clamp, clamp_range_mm=[low, high],
                  nut_flats_mm=nut_flats, nut_height_mm=nut_height, washer_bore_mm=washer_id,
                  washer_diameter_mm=washer_od, washer_thickness_mm=washer_h,
                  washer_inner_chamfer_mm=c, washer_outer_chamfer_mm=e,
                  representation=f"{system} bolt, clearance-bore nut and two separately modeled chamfered washers")
    return script, result


def hr_countersunk_bolt(dimensions, size, length, grade):
    row, result = sourced_row(dimensions, HR_COUNTERSUNK_STANDARD, size)
    if length not in row["lengths_mm"]:
        raise ValueError(f"{length:g} mm is outside the Table 2 length schedule for {size}")
    if grade not in dimensions["bolt_property_classes"]:
        raise ValueError(f"{grade} is not available in this bolt recipe")
    pitch = positive_mm(row["pitch_mm"], "Thread pitch")
    shank = positive_mm(row["diameter_mm"], "Nominal shank diameter") / 2
    head = sum(row["head_diameter_limits_mm"]) / 4
    height = positive_mm(row["nominal_head_height_mm"], "Nominal head height")
    fillet = sum(row["fillet_radius_limits_mm"]) / 2
    slot_span, slot_width, slot_depth = (sum(row[field]) / 2 for field in
                                       ("slot_span_limits_mm", "slot_width_limits_mm", "slot_depth_limits_mm"))
    land = height - (head - shank) - fillet * (math.sqrt(2) - 1)
    if not 0 < land < height or math.hypot(slot_span, slot_width) / 2 >= head - max(0, slot_depth - land):
        raise ValueError("The countersink profile must contain the head slot")
    reference = row["reference_thread_lengths_mm"][0 if length <= 125 else 1]
    minimum_unthreaded = length - reference - 5 * pitch
    fully_threaded = length in row["fully_threaded_lengths_mm"]
    if fully_threaded:
        unthreaded, full_thread = height, height + 2 * pitch
        limits = [None, height + 4 * pitch]
    else:
        unthreaded, full_thread = minimum_unthreaded + 3 * pitch, length - reference
        limits = [minimum_unthreaded, full_thread]
    thread_radius = positive_mm(shank - 3 * math.sqrt(3) * pitch / 16, "Thread pitch radius")
    tip_chamfer = 0.3 * pitch
    if not height <= unthreaded < full_thread < length - tip_chamfer:
        raise ValueError("The bolt must leave room for the runout and thread envelope")
    arc = [(shank + fillet * (1 + math.cos(math.pi + i * math.pi / 32)),
            height + fillet * math.sin(math.pi + i * math.pi / 32)) for i in range(8, 0, -1)]
    profile = [(head, 0), (head, land), *arc, (shank, height)]
    if not fully_threaded:
        profile.append((shank, unthreaded))
    profile.extend([(thread_radius, full_thread), (thread_radius, length - tip_chamfer),
                    (thread_radius - tip_chamfer, length)])
    result.update(diameter_mm=2 * shank, length_mm=length, pitch_mm=pitch, property_class=grade,
                  head_diameter_mm=2 * head, head_height_mm=height, countersink_angle_deg=90,
                  head_land_mm=land, fillet_radius_mm=fillet, slot_span_mm=slot_span,
                  slot_width_mm=slot_width, slot_depth_mm=slot_depth, fully_threaded=fully_threaded,
                  unthreaded_length_mm=unthreaded, full_thread_start_mm=full_thread,
                  unthreaded_min_mm=limits[0], full_thread_start_max_mm=limits[1],
                  length_of_full_thread_envelope_mm=length - tip_chamfer - full_thread,
                  thread_pitch_diameter_mm=2 * thread_radius, tip_chamfer_mm=tip_chamfer,
                  datum="Head top Z = 0 mm, nominal overall length along +Z",
                  representation="90-degree slotted HR countersunk bolt with a simplified pitch-diameter thread envelope")
    return (f'units("mm")\ncomponent = revolve({profile}, segs=96)'
            f' | cut(box({slot_span},{slot_width},{slot_depth + 1},z0=-1))\n'), result


def hv_fit_bolt(dimensions, size, length):
    row, result = sourced_row(dimensions, HV_FIT_BOLT_STANDARD, size)
    if length not in row["lengths_mm"]:
        raise ValueError(f"{length:g} mm is outside the Table 2 length schedule for {size}")
    diameter = positive_mm(row["diameter_mm"], "Nominal thread diameter")
    pitch = positive_mm(row["pitch_mm"], "Thread pitch")
    fit = sum(row["fit_diameter_limits_mm"]) / 4
    flats = sum(row["across_flats_limits_mm"]) / 2
    corner = flats / math.sqrt(3)
    head_height = positive_mm(row["nominal_head_height_mm"], "Head height")
    face = sum(row["bearing_face_height_limits_mm"]) / 2
    bearing = positive_mm(row["minimum_bearing_diameter_mm"], "Bearing diameter") / 2
    fillet = positive_mm(row["minimum_fillet_radius_mm"], "Under-head fillet radius")
    if not diameter / 2 < fit < fit + fillet < bearing or 2 * (fit + fillet) > row["maximum_fillet_diameter_mm"]:
        raise ValueError("The under-head fillet must fit between the fitted shaft and the bearing face")
    if not bearing + face <= flats / 2 or 2 * corner < row["minimum_across_corners_mm"]:
        raise ValueError("The raised bearing face and across-corners dimension must fit the hex head")
    bevel_angle = 22.5
    top_radius = 0.49 * flats
    bevel_depth = (corner - top_radius) * math.tan(math.radians(bevel_angle))
    wrench_height = head_height - face - bevel_depth
    if wrench_height < row["minimum_wrenching_height_mm"]:
        raise ValueError("The head bevel must leave the required wrenching height")
    full_thread = length - positive_mm(row["reference_thread_length_mm"], "Reference thread length")
    runout = positive_mm(row["maximum_runout_mm"], "Runout length")
    unthreaded = full_thread - runout
    tip_chamfer = 0.3 * pitch
    if not fillet < unthreaded < full_thread < length - tip_chamfer or runout < 1.5 * pitch:
        raise ValueError("The bolt must leave the required length for the fitted shaft and threaded end")
    thread_radius = positive_mm(diameter / 2 - 3 * math.sqrt(3) * pitch / 16, "Thread pitch radius")
    arc = [(fit + fillet * (1 - math.sin(i * math.pi / 16)),
            fillet * (1 - math.cos(i * math.pi / 16))) for i in range(8)]
    shape = [(bearing + face, -1.25 * face), (bearing + face, -face), (bearing, 0), *arc,
             (fit, fillet), (fit, unthreaded), (thread_radius, full_thread),
             (thread_radius, length - tip_chamfer), (thread_radius - tip_chamfer, length)]
    cutter_radius = corner + 0.1
    cutter_depth = (cutter_radius - top_radius) * math.tan(math.radians(bevel_angle))
    bevel = [(top_radius, -head_height), (cutter_radius, cutter_depth - head_height), (cutter_radius, 0)]
    result.update(diameter_mm=diameter, length_mm=length, pitch_mm=pitch,
                  property_class=dimensions["bolt_property_class"], fit_class="b11", fit_diameter_mm=2 * fit,
                  across_flats_mm=flats, across_corners_mm=2 * corner, head_height_mm=head_height,
                  head_bevel_angle_deg=bevel_angle, wrenching_height_mm=wrench_height,
                  bearing_diameter_mm=2 * bearing, bearing_face_height_mm=face, fillet_radius_mm=fillet,
                  unthreaded_length_mm=unthreaded, full_thread_start_mm=full_thread, runout_length_mm=runout,
                  thread_pitch_diameter_mm=2 * thread_radius, tip_chamfer_mm=tip_chamfer,
                  datum="Raised head bearing face Z = 0 mm, nominal under-head length along +Z",
                  representation="HV hexagon fit bolt with b11 fitted shank and a smooth pitch-diameter thread envelope")
    return (
        'units("mm")\n'
        f"component = cyl({corner},{head_height - face + 0.1},segs=6,z0={-head_height - 0.1})"
        f" | intersect(revolve({bevel},segs=96)) | union(revolve({shape},segs=96))\n"
    ), result


def hrc_cup_head_bolt(dimensions, size, length, state):
    row, result = sourced_row(dimensions, HRC_BOLT_STANDARD, size)
    if length not in row["lengths_mm"]:
        raise ValueError(f"{length:g} mm is outside the TCB length schedule for {size}")
    if state not in ("pre-installation", "installed"):
        raise ValueError("The spline state must be pre-installation or installed")
    diameter = positive_mm(row["diameter_mm"], "Nominal thread diameter")
    pitch = positive_mm(row["pitch_mm"], "Thread pitch")
    shank = diameter / 2
    head = positive_mm(row["minimum_head_diameter_mm"], "Head diameter") / 2
    bearing = positive_mm(row["minimum_bearing_diameter_mm"], "Bearing diameter") / 2
    head_height = positive_mm(row["nominal_head_height_mm"], "Head height")
    dome = positive_mm(row["nominal_dome_radius_mm"], "Dome radius")
    fillet = positive_mm(row["minimum_fillet_radius_mm"], "Under-head fillet radius")
    if not shank + fillet < bearing < head < dome:
        raise ValueError("The dome and bearing face must surround the under-head fillet")
    crown = 0.55 * head
    start = math.sqrt(dome ** 2 - crown ** 2)
    rim = 0.4
    if start - math.sqrt(dome ** 2 - head ** 2) + rim >= head_height:
        raise ValueError("The head must leave room for the domed face and rim")
    top = [(radius, -head_height + start - math.sqrt(dome ** 2 - radius ** 2))
           for radius in (crown + (head - crown) * i / 12 for i in range(13))]
    arc = [(shank + fillet * (1 - math.sin(i * math.pi / 16)),
            fillet * (1 - math.cos(i * math.pi / 16))) for i in range(8)]
    minimum, maximum = row["runout_limits_mm"][f"{length:g}"]
    fully_threaded = minimum is None
    if fully_threaded:
        plain, thread_start = fillet, min(maximum, fillet + 2 * pitch)
    else:
        plain, thread_start = max(minimum, maximum - 2 * pitch), maximum
    thread_radius = positive_mm(shank - 3 * math.sqrt(3) * pitch / 16, "Thread pitch radius")
    tip_runout = 0.4 * pitch
    if not fillet <= plain < thread_start < length - tip_runout or thread_start - plain < 1.5 * pitch:
        raise ValueError("The length schedule must leave space for the selected thread runout")
    flats = sum(row["spline_flats_limits_mm"]) / 2
    crest = flats / math.sqrt(3)
    valley = flats / (2 * math.cos(math.pi / 12))
    if 2 * crest < row["spline_corners_minimum_mm"]:
        raise ValueError("The spline envelope must meet the specified diameter across corners")
    engagement = positive_mm(row["spline_engagement_minimum_mm"], "Spline engagement length")
    extra = (row["spline_extension_maximum_mm"] - engagement) / 2
    positive_mm(extra, "Break-neck and lead allowance")
    neck = min(flats / 2, thread_radius) * 0.82
    shear_plane = length + 0.2 * extra
    spline_start = length + 0.35 * extra
    end = length + engagement + extra
    section = [*top, (head, -rim), (bearing, 0), *arc, (shank, fillet)]
    if plain > fillet:
        section.append((shank, plain))
    section.extend([(thread_radius, thread_start), (thread_radius, length - tip_runout), (neck, length),
                    (neck, shear_plane)])
    spline = ""
    if state == "pre-installation":
        stem = 0.995 * flats / 2
        overlap = 0.1 * extra
        section.extend([(stem, spline_start), (stem, spline_start + overlap)])
        # Two hexagons rotated by 30 degrees give twelve alternating crests and valleys.
        perimeter = []
        for i in range(24):
            radius = valley if i % 2 else crest
            angle = math.radians(0.75) + i * math.pi / 12
            perimeter.append((radius * math.cos(angle), radius * math.sin(angle)))
        lead = [(0.92 * x, 0.92 * y) for x, y in perimeter]
        loft = [(spline_start, perimeter), (spline_start + engagement, perimeter), (end, lead)]
        spline = f" | union(loft({loft},segs=24))"
    result.update(diameter_mm=diameter, length_mm=length, pitch_mm=pitch,
                  property_class=dimensions["bolt_property_class"], head_diameter_mm=2 * head,
                  head_height_mm=head_height, minimum_bearing_diameter_mm=2 * bearing,
                  under_head_fillet_mm=fillet, dome_radius_mm=dome, spline_state=state,
                  spline_flats_mm=flats, spline_across_corners_mm=2 * crest,
                  spline_engagement_mm=engagement, spline_extension_mm=engagement + extra,
                  shear_plane_z_mm=shear_plane, break_neck_diameter_mm=2 * neck,
                  end_z_mm=end if spline else shear_plane, fully_threaded=fully_threaded,
                  unthreaded_length_mm=plain, full_thread_start_mm=thread_start,
                  unthreaded_min_mm=minimum, full_thread_start_max_mm=maximum,
                  thread_pitch_diameter_mm=2 * thread_radius,
                  datum="Head bearing plane Z = 0 mm, nominal bolt length excludes the spline",
                  representation=f"HRC cup-head bolt, {state} geometry, smooth pitch-diameter thread envelope")
    return f'units("mm")\ncomponent = revolve({section},segs=96){spline}\n', result


def rebar(dimensions, size, length, ribs, grade=None):
    row, result = dimension_row(dimensions, REBAR_STANDARD, size, metric_thread=False)
    nominal = result["diameter_mm"]
    default_grade = row["grade"]
    grade = default_grade if grade is None else grade
    if grade not in row.get("grades", [default_grade]):
        raise ValueError(f"Reinforcement grade {grade} is unavailable for {size}")
    result.update(length_mm=length, nominal_area_mm2=positive_mm(row["nominal_area_mm2"], "Nominal area"),
                  grade=grade, datum="Bar axis along +Z, square cut at Z = 0 mm")
    if "nominal_mass_kg_per_m" in row:
        result["nominal_mass_kg_per_m"] = positive_number(row["nominal_mass_kg_per_m"], "Nominal mass per metre")
    if not ribs:
        result.update(representation="Straight reinforcing bar with nominal circular section")
        return f'units("mm")\ncomponent = cyl({nominal / 2}, {length}, segs=64, z0=0)\n', result
    if "cad_core_mm" not in row or grade != default_grade:
        raise ValueError(f"No CAD rib profile has been reviewed for {grade} diameter {nominal:g} mm")
    core = positive_mm(row["cad_core_mm"], "CAD core diameter") / 2
    height = positive_mm(row["cad_rib_height_mm"], "CAD rib height")
    pitch = positive_mm(row["cad_rib_pitch_mm"], "CAD rib spacing")
    crest_width = positive_mm(row["cad_rib_crest_mm"], "CAD rib crest width")
    slope = positive_number(row["cad_rib_slope_deg"], "CAD rib flank angle")
    skew = positive_number(row["cad_rib_skew"], "Axial rib skew per transverse millimetre")
    if not core < nominal / 2 < core + height or not 0 < slope < 90:
        raise ValueError("The nominal diameter must fall between the core and rib crest diameters")
    root_half = crest_width / 2 + height / math.tan(math.radians(slope))
    radius = core + height
    if 2 * root_half >= pitch:
        raise ValueError("Rib flanks must fit within one pitch")
    margin = radius * skew + pitch
    profile = [(core, -margin)]
    for i in range(math.ceil((length + margin) / pitch) + 1):
        middle = i * pitch
        profile.extend([(core, middle - root_half), (radius, middle - crest_width / 2),
                        (radius, middle + crest_width / 2), (core, middle + root_half)])
    end = profile[-1][1] + margin
    profile.append((core, end))
    corners = [(x,y,z + x * skew) for z in (-margin,end)
               for y in (-radius,radius) for x in (-radius,radius)]
    script = (
        'units("mm")\n'
        f"component = revolve({profile}, segs=48)"
        f' | deform("lattice", corners={corners})'
        f" | intersect(box({4 * radius}, {4 * radius}, {length}, z0=0))\n"
    )
    result.update(core_diameter_mm=2 * core, rib_height_mm=height, rib_pitch_mm=pitch,
                  rib_crest_mm=crest_width, rib_slope_deg=slope, rib_axial_skew=skew,
                  representation="Straight reinforcing bar with selected continuous slanted CAD ribs")
    return script, result


def rounded_rivet_head(radius, height):
    profile = [(radius * math.sin(math.pi / 2 * step / 24),
                -height * math.cos(math.pi / 2 * step / 24))
               for step in range(24)]
    return profile + [(radius, 0)]


def solid_rivet(dimensions, size, length_code, standard):
    row, result = sourced_row(dimensions, standard, size)
    if length_code not in row["length_codes"]:
        raise ValueError(f"{size} does not have a reviewed length dash number {length_code}")
    shank = positive_number(row["diameter_in"], "Shank diameter (in)") * MM_PER_INCH / 2
    head = positive_number(row["head_diameter_in"], "Head diameter (in)") * MM_PER_INCH / 2
    length = length_code * MM_PER_INCH / 16
    if shank >= head or length <= 0:
        raise ValueError("The head must be wider than the shank and length must be positive")
    if standard == UNIVERSAL_RIVET_DRAWING:
        height = positive_number(row["head_height_in"], "Head height (in)") * MM_PER_INCH
        profile = rounded_rivet_head(head, height) + [(shank,0), (shank,length)]
        description = "Universal-head solid rivet with a rounded nominal head envelope"
        datum = "Head bearing face Z = 0 mm, unset tail along +Z"
    else:
        height = (head - shank) / math.tan(math.radians(50))
        if height >= length:
            raise ValueError("The countersunk head must leave an unset shank")
        profile = [(head,0), (shank,height), (shank,length)]
        result.update(countersink_angle_deg=100)
        description = "100-degree countersunk solid rivet with a nominal sharp head edge"
        datum = "Head top Z = 0 mm, unset tail along +Z"
    result.update(length_mm=length, length_code=length_code, part_number=f"{standard[:-1]}{size}-{length_code}",
                  head_height_mm=height, head_diameter_mm=2 * head, diameter_mm=2 * shank,
                  alloy=row["alloy"], surface_finish=row.get("surface_finish"),
                  datum=datum, representation=description)
    return f'units("mm")\ncomponent = revolve({profile}, segs=64)\n', result


def blind_rivet(dimensions, size, grip_code, standard):
    row, result = sourced_row(dimensions, standard, size)
    if str(grip_code) not in row["grip_sizes"]:
        raise ValueError(f"{size} does not have a reviewed grip dash number {grip_code}")
    variant = row["grip_sizes"][str(grip_code)]
    length = positive_number(variant["sleeve_length_in"], "Sleeve length (in)") * MM_PER_INCH
    shank = positive_number(row["diameter_in"], "Shank diameter (in)") * MM_PER_INCH / 2
    head = positive_number(row["head_diameter_in"], "Head diameter (in)") * MM_PER_INCH / 2
    bore = positive_number(row["cad_bore_in"], "Selected sleeve opening (in)") * MM_PER_INCH / 2
    if not bore < shank < head:
        raise ValueError("The opening and shank must fit in the sleeve and head")
    if row["head"] == "universal":
        height = positive_number(row["head_height_in"], "Head height (in)") * MM_PER_INCH
        profile = rounded_rivet_head(head, height) + [(shank,0), (shank,length)]
        datum = "Head bearing face Z = 0 mm, unset tail along +Z"
    elif row["head"] in ("flush", "flush shear"):
        slope = math.tan(math.radians(50))
        cone_end = (head - shank) / slope
        setback = 0
        if "head_setback_in" in row:
            setback = positive_number(row["head_setback_in"], "Head setback (in)") * MM_PER_INCH
        if not setback < cone_end < length:
            raise ValueError("The countersunk cone must leave room for the sleeve")
        if setback:
            result.update(theoretical_head_diameter_mm=2 * head, head_setback_mm=setback)
            head -= setback * slope
        height = cone_end - setback
        profile = [(head,setback), (shank,cone_end), (shank,length)]
        result.update(countersink_angle_deg=100)
        datum = "Theoretical head plane Z = 0 mm, unset tail along +Z" if setback else "Head top Z = 0 mm, unset tail along +Z"
    else:
        raise ValueError("Expected a universal, flush or flush shear blind rivet head")
    script = (
        'units("mm")\n'
        f"component = revolve({profile}, segs=64)"
        f" | cut(cyl({bore}, {length + height + 2}, segs=64, z0={-height - 1}))\n"
    )
    result.update(length_mm=length, grip_code=grip_code, part_number=f"{size}-{grip_code:02d}",
                  grip_range_in=variant["grip_range_in"], required_hole_range_in=row["hole_range_in"],
                  head_height_mm=height, head_diameter_mm=2 * head, diameter_mm=2 * shank,
                  cad_bore_mm=2 * bore, sleeve_alloy=row["alloy"], stem_material=row["stem_material"],
                  datum=datum, representation=f"{row['head'].capitalize()} head unset blind rivet sleeve envelope")
    return script, result


def metric_blind_rivet(dimensions, size, length, *, mandrel_projection=None,
                      standard=OPEN_BLIND_RIVET_STANDARD):
    row, result = sourced_row(dimensions, standard, size)
    check_length(row, size, length, "mm")
    shank = row["diameter_mm"] / 2
    head = row["maximum_head_diameter_mm"] / 2
    height = row["maximum_head_height_mm"]
    stem = row["maximum_mandrel_diameter_mm"] / 2
    projection_minimum = row["minimum_mandrel_projection_mm"]
    projection = projection_minimum if mandrel_projection is None else mandrel_projection
    if not math.isfinite(projection) or projection < projection_minimum:
        raise ValueError(f"{size} mm requires at least {projection_minimum:g} mm of mandrel projection")
    bore = stem + 0.01
    if not 0 < stem < bore < shank < head:
        raise ValueError("The mandrel and clearance bore must fit inside the rivet body")
    if "countersink_angle_deg" in dimensions:
        angle = dimensions["countersink_angle_deg"]
        cone_end = (head - shank) / math.tan(math.radians(angle / 2))
        if not 0 < cone_end <= height or cone_end >= length:
            raise ValueError("The countersunk head must fit within the height and sleeve limits")
        height = cone_end
        top = 0
        head_profile = [(bore, top), (head, top), (shank, cone_end)]
        datum = "Head top Z = 0 mm, unset tail along +Z"
        head_description = "120-degree countersunk sleeve head"
        result["countersink_angle_deg"] = angle
    else:
        top = -height
        head_profile = [(bore + (head - bore) * math.sin(math.pi / 2 * step / 24),
                         -height * math.cos(math.pi / 2 * step / 24))
                        for step in range(24)]
        head_profile.extend(((head, 0), (shank, 0)))
        datum = "Head bearing face Z = 0 mm, unset tail along +Z"
        head_description = "rounded sleeve head"
    closed_end = dimensions.get("closed_end", False)
    if closed_end:
        cap_thickness = shank * 0.24
        cap_inside = length - cap_thickness
        pocket_start = cap_inside - stem
        pocket_radius = (shank + bore) / 2
        body_end = [(shank, length), (0, length), (0, cap_inside), (pocket_radius, cap_inside),
                    (pocket_radius, pocket_start), (bore, pocket_start)]
        bulb_start = pocket_start + cap_thickness / 4
        bulb_end = cap_inside - cap_thickness / 4
        bulb_radius = pocket_radius - 0.01
        blind_length = length
        result.update(cad_cap_thickness_mm=cap_thickness, cad_mandrel_bulb_end_mm=bulb_end)
    else:
        body_end = [(shank, length), (bore, length)]
        blind_extension = row["maximum_blind_length_allowance_mm"]
        blind_length = length + blind_extension
        bulb_start = length + blind_extension / 4
        bulb_end = blind_length
        bulb_radius = (shank + stem) / 2
    body = head_profile + body_end + [head_profile[0]]
    tip = top - projection
    mandrel = [(0, tip), (stem, tip + stem), (stem, bulb_start)]
    mandrel.extend((bulb_radius * math.cos(math.pi / 2 * step / 24),
                    bulb_start + (bulb_end - bulb_start) * math.sin(math.pi / 2 * step / 24))
                   for step in range(24))
    mandrel.append((0, bulb_end))
    script = (f'units("mm")\nSleeve = revolve({body}, segs=64)\n'
              f'Mandrel = revolve({mandrel}, segs=64)\n')
    end = "closed" if closed_end else "open"
    result.update(length_mm=length, diameter_mm=2 * shank, head_diameter_mm=2 * head, head_height_mm=height,
                  mandrel_diameter_mm=2 * stem, mandrel_projection_mm=projection, cad_bore_mm=2 * bore,
                  blind_length_mm=blind_length, maximum_blind_length_mm=blind_length + 1,
                  grip_range_mm=row["grip_ranges_mm"][f"{length:g}"], hole_range_mm=row["hole_range_mm"],
                  sleeve_material=dimensions.get("sleeve_material", "Aluminium alloy"),
                  mandrel_material=dimensions.get("mandrel_material", "Steel"),
                  datum=datum,
                  representation=f"Unset {end}-end blind rivet with {head_description} and separate break-pull mandrel")
    return script, result


def aircraft_bolt(dimensions, size, grip_code, standard):
    row, result = sourced_row(dimensions, standard, size)
    if str(grip_code) not in row["grip_sizes"]:
        raise ValueError(f"{size} does not have a reviewed grip dash number {grip_code}")
    variant = row["grip_sizes"][str(grip_code)]
    grip = positive_number(variant["grip_in"], "Nominal grip (in)") * MM_PER_INCH
    length = positive_number(variant["length_in"], "Under-head length (in)") * MM_PER_INCH
    diameter = positive_number(row["body_diameter_in"], "Grip diameter (in)") * MM_PER_INCH
    nominal = positive_number(row["thread_diameter_in"], "Thread nominal diameter (in)") * MM_PER_INCH
    pitch = MM_PER_INCH / positive_number(row["threads_per_in"], "Threads per inch")
    flats = positive_number(row["head_flats_in"], "Head width across flats (in)") * MM_PER_INCH
    height = positive_number(row["head_height_in"], "Head height (in)") * MM_PER_INCH
    thread = positive_mm(nominal - 3 * math.sqrt(3) * pitch / 8, "Pitch-diameter envelope")
    if grip >= length or not thread < diameter < flats:
        raise ValueError("The grip and head must fit the threaded bolt envelope")
    shaft = [(diameter / 2, -height / 2), (diameter / 2, grip),
             (thread / 2, grip), (thread / 2, length)]
    script = (
        'units("mm")\n'
        f"component = cyl({flats / math.sqrt(3)}, {height}, segs=6, z0={-height})"
        f" | union(revolve({shaft}, segs=64))\n"
    )
    result.update(length_mm=length, grip_mm=grip, grip_code=grip_code, part_number=variant["designation"],
                  body_diameter_mm=diameter, pitch_mm=pitch, pitch_diameter_mm=thread,
                  head_flats_mm=flats, head_height_mm=height, thread_class=row["thread_class"],
                  material=row["material"], surface_finish=row["surface_finish"],
                  datum="Head bearing plane Z = 0 mm, grip and threaded end along +Z",
                  representation="Undrilled hex-head aircraft bolt with sized grip and smooth thread envelope")
    return script, result


def aircraft_screw(dimensions, size, length_code, standard, material_code=None):
    if standard == FLUSH_AIRCRAFT_SCREW_DRAWING:
        return flush_aircraft_screw(dimensions, size, length_code, material_code)
    if "materials" in dimensions:
        return structural_pan_screw(dimensions, size, length_code, material_code)
    if material_code is not None:
        raise ValueError("This MS27039F recipe documents only the default material")
    row, result = sourced_row(dimensions, standard, size)
    if str(length_code) not in row["length_sizes"]:
        raise ValueError(f"{size} does not have a reviewed length dash number {length_code}")
    variant = row["length_sizes"][str(length_code)]
    length = positive_number(variant["length_in"], "Under-head length (in)") * MM_PER_INCH
    grip = positive_number(variant["grip_in"], "Grip (in)") * MM_PER_INCH
    diameter = positive_number(row["body_diameter_in"], "Grip diameter (in)") * MM_PER_INCH
    major = positive_number(row["thread_diameter_in"], "Thread nominal diameter (in)") * MM_PER_INCH
    pitch = MM_PER_INCH / positive_number(row["threads_per_in"], "Threads per inch")
    height = positive_number(row["head_height_in"], "Head height (in)") * MM_PER_INCH
    minor = positive_mm(major - 3 * math.sqrt(3) * pitch / 8, "Thread pitch diameter")
    if grip >= length or minor >= diameter:
        raise ValueError("The grip must leave room for a narrower threaded portion")
    head, recess, recess_data = pan_head(row, height)
    shaft = [(diameter / 2, -height / 3), (diameter / 2, grip),
             (minor / 2, grip), (minor / 2, length)]
    result.update(recess_data)
    result.update(length_mm=length, length_code=length_code, part_number=variant["designation"],
                  grip_mm=grip, body_diameter_mm=diameter, pitch_mm=pitch, pitch_diameter_mm=minor,
                  head_height_mm=height, thread_class=row["thread_class"], material=row["material"],
                  surface_finish=row["surface_finish"], datum="Head bearing plane Z = 0 mm",
                  representation="Structural pan-head screw with simplified type I cross recess and thread envelope")
    return f'units("mm")\nfastener = {head} | union(revolve({shaft}, segs=64)){recess}\n', result


def structural_pan_screw(dimensions, size, length_code, material_code):
    lookup_size = "10-32" if size == "1 alloy steel" else size
    row, result = sourced_row(dimensions, AIRCRAFT_SCREW_DRAWING, lookup_size)
    if str(length_code) not in row["length_sizes"]:
        raise ValueError(f"{size} does not have a reviewed length dash number {length_code}")
    material_code = "-" if material_code is None else material_code
    if material_code not in dimensions["materials"]:
        raise ValueError(f"Unknown MS27039F material code: {material_code}")
    if size != lookup_size and material_code != "-":
        raise ValueError(f"Material code {material_code} is incompatible with {size}")
    variant = row["length_sizes"][str(length_code)]
    length = positive_number(variant["length_in"], "Under-head length (in)") * MM_PER_INCH
    listed_grip = variant["grip_in"]
    grip = positive_number(.032 if listed_grip is None else listed_grip, "Grip (in)") * MM_PER_INCH
    diameter = positive_number(row["body_diameter_in"], "Grip diameter (in)") * MM_PER_INCH
    major = positive_number(row["thread_diameter_in"], "Thread nominal diameter (in)") * MM_PER_INCH
    pitch = MM_PER_INCH / positive_number(row["threads_per_in"], "Threads per inch")
    height = positive_number(row["head_height_in"], "Head height (in)") * MM_PER_INCH
    fillet = positive_number(row["fillet_radius_in"], "Under-head fillet radius (in)") * MM_PER_INCH
    tip = positive_number(row["tip_chamfer_in"], "End chamfer (in)") * MM_PER_INCH
    thread = positive_mm(major - 3 * math.sqrt(3) * pitch / 8, "Thread pitch diameter")
    if not fillet < grip < length - tip or not tip < thread / 2 < diameter / 2:
        raise ValueError("The grip and end chamfer must fit the threaded screw envelope")
    shaft = [
        (diameter / 2 + fillet * (1 - math.sin(angle)), fillet * (1 - math.cos(angle)))
        for angle in (step * math.pi / 12 for step in range(7))
    ]
    shaft.extend([(diameter / 2, grip), (thread / 2, grip),
                  (thread / 2, length - tip), (thread / 2 - tip, length)])
    head, recess, recess_data = pan_head(row, height, shaft)
    result.update(recess_data)
    result.update(
        size=size, length_mm=length, length_code=length_code,
        part_number=f'MS27039{material_code}{row["dash_prefix"]}{length_code:02d}',
        length_tolerance_mm=[-.015 * MM_PER_INCH, .032 * MM_PER_INCH],
        grip_mm=grip, table_grip_mm=None if listed_grip is None else grip,
        grip_tolerance_mm=[0, .032 * MM_PER_INCH] if listed_grip is None else [-.015 * MM_PER_INCH, .015 * MM_PER_INCH],
        body_diameter_mm=diameter, pitch_mm=pitch, pitch_diameter_mm=thread, head_height_mm=height,
        fillet_radius_mm=fillet, tip_chamfer_mm=tip, thread_class=row["thread_class"], material_code=material_code,
        **dimensions["materials"][material_code],
        datum="Head bearing plane Z = 0 mm",
        representation="Structural pan-head screw with tangent fillet, smooth thread envelope and simplified cross recess",
    )
    return f'units("mm")\nfastener = {head}{recess}\n', result


def flush_aircraft_screw(dimensions, size, length_code, material_code):
    lookup_size = size.removesuffix(" CRES") if "materials" in dimensions else size
    row, result = sourced_row(dimensions, FLUSH_AIRCRAFT_SCREW_DRAWING, lookup_size)
    if str(length_code) not in row["length_sizes"]:
        raise ValueError(f"{size} does not have a reviewed length dash number {length_code}")
    variant = row["length_sizes"][str(length_code)]
    material_code = "C" if material_code is None else material_code
    materials = dimensions.get("materials")
    if materials is None:
        if material_code != "C":
            raise ValueError("This MS24693K recipe documents only the C material code")
        material = {key: row[key] for key in ("material", "surface_finish")}
        part_number = variant["designation"]
    else:
        if material_code not in materials:
            raise ValueError(f"Unknown MS24693K material code: {material_code}")
        if size.endswith(" CRES") and material_code not in ("C", "suffix-B"):
            raise ValueError(f"Material code {material_code} is incompatible with {size}")
        material = materials[material_code]
        dash = f"{length_code}B" if material_code == "suffix-B" else f"{material_code}{length_code}"
        part_number = f"MS24693-{dash}"
        result.update(
            sharp_head_limits_mm=[limit * MM_PER_INCH for limit in row["sharp_head_limits_in"]],
            length_tolerance_mm=[-variant["length_minus_tolerance_in"] * MM_PER_INCH, 0],
        )
    result["size"] = size
    length = positive_number(variant["length_in"], "Overall length (in)") * MM_PER_INCH
    major = positive_number(row["thread_diameter_in"], "Thread nominal diameter (in)") * MM_PER_INCH
    pitch = MM_PER_INCH / positive_number(row["threads_per_in"], "Threads per inch")
    thread = positive_mm(major - 3 * math.sqrt(3) * pitch / 8, "Thread pitch diameter")
    head = positive_number(row["head_diameter_in"], "Selected sharp head diameter (in)") * MM_PER_INCH
    span = positive_mm(row["recess_span_mm"], "Cross recess span")
    width = positive_mm(row["recess_width_mm"], "Cross recess arm width")
    depth = positive_mm(row["recess_depth_mm"], "Cross recess depth")
    height = (head - major) / (2 * math.tan(math.radians(50)))
    thread_start = height + pitch if variant["length_in"] <= 2 else length - 1.75 * MM_PER_INCH
    if not width < span < head or not depth < height < thread_start < length:
        raise ValueError("The screw length must accommodate the countersunk head, recess and thread runout")
    profile = [(head / 2, 0), (major / 2, height), (major / 2, thread_start),
               (thread / 2, thread_start), (thread / 2, length)]
    mouth = cross_outline(span / 2, width / 2)
    floor = cross_outline(span / 4, width / 4)
    # Continue the taper above the face so the boolean opens the entire recess.
    overshoot = depth / 10
    entry = [(x * 1.05, y * 1.05) for x, y in mouth]
    cavity = [(-overshoot, entry), (depth, floor)]
    result.update(length_mm=length, length_code=length_code, part_number=part_number,
                  head_height_mm=height, head_diameter_mm=head, countersink_angle_deg=100,
                  pitch_mm=pitch, pitch_diameter_mm=thread, thread_start_mm=thread_start,
                  thread_class=row["thread_class"], material_code=material_code, **material,
                  recess_type="cross", recess_span_mm=span, recess_width_mm=width, recess_depth_mm=depth,
                  datum="Head top Z = 0 mm, tip along +Z",
                  representation="100-degree flat countersunk machine screw with a simplified cross recess and smooth thread envelope")
    return f'units("mm")\nfastener = revolve({profile}, segs=64) | cut(loft({cavity}, segs=12))\n', result


def countersunk_washer(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    outer = positive_number(row["outside_diameter_in"], "Outside diameter (in)") * MM_PER_INCH / 2
    throat = positive_number(row["bore_in"], "Bore (in)") * MM_PER_INCH / 2
    mouth = positive_number(row["mouth_in"], "Chamfer mouth (in)") * MM_PER_INCH / 2
    height = positive_number(row["thickness_in"], "Thickness (in)") * MM_PER_INCH
    depth = mouth - throat
    if not throat < mouth < outer or depth >= height:
        raise ValueError("The 45-degree chamfer must leave a straight bore and a bearing face")
    tool = [(mouth, -1), (mouth, 0), (throat, depth), (throat, height + 1)]
    result.update(outside_diameter_mm=2 * outer, bore_mm=2 * throat, mouth_diameter_mm=2 * mouth,
                  thickness_mm=height, chamfer_depth_mm=depth, chamfer_angle_deg=45,
                  material=row["material"], surface_finish=row["surface_finish"],
                  datum="Chamfered bolt-head face Z = 0 mm, opposite bearing face along +Z",
                  representation="High-strength washer with a single 45-degree bolt-fillet relief")
    return (f'units("mm")\ncomponent = cyl({outer}, {height}, segs=64, z0=0)'
            f' | cut(revolve({tool}, segs=64))\n'), result


def beveled_washer(dimensions, size, standard, *, transverse_width=None):
    row, result = sourced_row(dimensions, standard, size)
    metric = "side_mm" in row
    scale = 1 if metric else MM_PER_INCH
    unit = "mm" if metric else "in"
    side = positive_number(row[f"side_{unit}"], f"Washer side ({unit})") * scale
    thickness = positive_number(row[f"mean_thickness_{unit}"], f"Mean thickness ({unit})") * scale
    bore = positive_number(row[f"bore_{unit}"], f"Washer bore ({unit})") * scale
    half_side = side / 2
    width = side if transverse_width is None else positive_mm(transverse_width, "Transverse width")
    if width < side:
        raise ValueError(f"The transverse width must be at least {side:g} mm")
    low, high = thickness - half_side / 6, thickness + half_side / 6
    near_edge = half_side
    shape = "square" if width == side else "rectangular"
    if "edge_distance_mm" in row and metric:
        near_edge = positive_mm(row["edge_distance_mm"], "Clipped edge distance")
    elif "edge_distance_in" in row and not metric:
        edge = positive_number(row["edge_distance_in"], "Clipped edge distance (in)")
        bolt = positive_number(row["bolt_diameter_in"], "Nominal bolt diameter (in)")
        if edge < bolt * 7 / 8:
            raise ValueError("The clipped edge must be at least 7/8 of the bolt diameter from the bore centre")
        near_edge = edge * MM_PER_INCH
    if f"edge_distance_{unit}" in row:
        shape = f"clipped {shape}"
        result["clipped_edge_distance_mm"] = near_edge
    far_edge = side - near_edge
    if low <= 0 or bore / 2 >= min(near_edge, far_edge):
        raise ValueError("The square beveled section must leave material around the bore and at the thin edge")
    outline = [(-near_edge, 0), (far_edge, 0), (far_edge, high), (-near_edge, low)]
    result.update(side_mm=side, transverse_width_mm=width, bore_mm=bore, mean_thickness_mm=thickness, taper=1 / 6,
                  edge_thickness_mm=[low, high], material=row["material"], surface_finish=row["surface_finish"],
                  datum="Flat bearing face Z = 0 mm, thickness rises along +X",
                  representation=f"Hardened {shape} washer with a 1:6 beveled bearing face and a cylindrical bore")
    return (
        'units("mm")\n'
        f"component = extrude2d({outline}, {-width / 2}, {width / 2}) | rot(90,0,0)"
        f" | cut(cyl({bore / 2}, {high + 2}, segs=64, z0=-1))\n"
    ), result


def direct_tension_indicator(dimensions, size, standard, designation, bump_count, bump_height):
    row, result = sourced_row(dimensions, standard, size)
    if designation not in dimensions["property_designations"]:
        raise ValueError(f"{designation} is not available in this indicator recipe")
    if not 4 <= bump_count <= 12:
        raise ValueError("The CAD indicator supports four to twelve equally spaced protrusions")
    bore, outside = (sum(row[field]) / 2 for field in ("bore_limits_mm", "outside_limits_mm"))
    thickness = positive_mm(row["minimum_body_thickness_mm"], "Body thickness")
    bump_height = positive_mm(bump_height, "Protrusion height")
    if (bump_height < row["minimum_protrusion_height_mm"]
            or thickness + bump_height > row["maximum_total_height_mm"]):
        raise ValueError("The protrusion height is outside the tabulated limits")
    near = row["minimum_protrusion_inner_diameter_mm"] / 2 + 0.15
    envelope = row["maximum_protrusion_outer_diameter_mm"] / 2
    if not bore / 2 < near < envelope < outside / 2:
        raise ValueError("The protrusion envelope must fit on the annular bearing face")
    half_width = min(0.7 * (envelope - near), 0.75 * near * math.tan(math.pi / bump_count))
    # Keep the outer corners within the maximum protrusion radius.
    far = math.sqrt(envelope ** 2 - half_width ** 2) - 0.15
    span = positive_mm(far - near, "Radial protrusion width")
    overlap = 0.25
    bump = (f"box({span},{2 * half_width},{bump_height + overlap},z0={thickness - overlap})"
            f" | move({(far + near) / 2},0,0)")
    body = (f"cyl({outside / 2},{thickness},segs=96,z0=0)"
            f" | cut(cyl({bore / 2},{thickness + 2},segs=96,z0=-1))")
    bumps = "".join(f" | union({bump} | rot(0,0,{360 * index / bump_count}))"
                    for index in range(bump_count))
    result.update(property_designation=designation, bore_mm=bore, outside_diameter_mm=outside,
                  thickness_mm=thickness, height_over_protrusions_mm=thickness + bump_height,
                  protrusion_count=bump_count, protrusion_height_mm=bump_height,
                  protrusion_radial_width_mm=span, protrusion_tangential_width_mm=2 * half_width,
                  protrusion_inner_diameter_mm=2 * near,
                  protrusion_outer_diameter_mm=2 * math.hypot(far, half_width),
                  datum="Uncompressed bottom bearing face Z = 0 mm",
                  representation="Uncompressed direct tension indicator with schematic rectangular protrusions")
    return f'units("mm")\ncomponent = {body}{bumps}\n', result


def dti_face_washer(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    bore, outside, thickness = (sum(row[field]) / 2 for field in
                                ("bore_limits_mm", "outside_limits_mm", "thickness_limits_mm"))
    inner, outer = bore / 2, outside / 2
    designation = row["face_designation"]
    if not 0 < inner < outer or thickness <= 0:
        raise ValueError("The face washer must have a positive annular section")
    if designation == "HB":
        inside, outside_chamfer = (sum(row[field]) / 2 for field in
                                   ("inside_chamfer_limits_mm", "outside_chamfer_limits_mm"))
        if (min(inside, outside_chamfer) <= 0 or max(inside, outside_chamfer) >= thickness
                or inner + inside >= outer - outside_chamfer):
            raise ValueError("The chamfers must leave flat faces and cylindrical bore and rim lands")
        profile = [(inner + inside, 0), (outer - outside_chamfer, 0), (outer, outside_chamfer),
                   (outer, thickness), (inner, thickness), (inner, inside)]
        result.update(inside_chamfer_mm=inside, outside_chamfer_mm=outside_chamfer, chamfer_angle_deg=45,
                      datum="Chamfered bolt-head bearing face Z = 0 mm",
                      representation="Bolt face washer with 45-degree inside and outside chamfers")
    elif designation == "HN":
        profile = [(inner, 0), (outer, 0), (outer, thickness), (inner, thickness)]
        result.update(datum="Lower bearing face Z = 0 mm",
                      representation="Plain nut face washer for the threaded portion of the bolt")
    else:
        raise ValueError("The face washer designation must be HB or HN")
    result.update(face_designation=designation, bore_mm=bore,
                  outside_diameter_mm=outside, thickness_mm=thickness)
    return f'units("mm")\ncomponent = revolve({[*profile, profile[0]]}, segs=96)\n', result


def spring_washer(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    bore = positive_number(row["bore_in"], "Selected bore diameter (in)") * MM_PER_INCH
    width = positive_number(row["width_in"], "Radial section width (in)") * MM_PER_INCH
    thickness = positive_number(row["thickness_in"], "Section thickness (in)") * MM_PER_INCH
    outside_max = positive_number(row["outside_max_in"], "Maximum outside diameter (in)") * MM_PER_INCH
    if bore + 2 * width >= outside_max:
        raise ValueError("The chosen section must fit between the bore and the maximum outside diameter")
    radius = (bore + width) / 2
    gap = math.radians(6)
    rise = 1.1 * thickness
    arc = math.tau - gap
    angles = [gap / 2 + arc * index / 96 for index in range(97)]
    path = [(radius * math.cos(angle), radius * math.sin(angle), rise * index / 96)
            for index, angle in enumerate(angles)]
    # Compensate for the helix's torsion in Sculta's parallel-transport frame
    # so the washer section stays radial as it travels around the axis.
    twist = math.degrees(rise / math.hypot(radius, rise / arc))
    section = [(-width / 2, -thickness / 2), (width / 2, -thickness / 2),
               (width / 2, thickness / 2), (-width / 2, thickness / 2)]
    result.update(bore_mm=bore, outside_diameter_max_mm=outside_max, section_width_mm=width,
                  section_thickness_mm=thickness, cad_opening_deg=math.degrees(gap), cad_end_rise_mm=rise,
                  material=row["material"], surface_finish=row["surface_finish"],
                  datum="Uncompressed washer around Z, lower cut-end centre at Z = 0 mm",
                  representation="Split helical spring washer with a rectangular section and selected free opening")
    return f'units("mm")\ncomponent = sweep({section}, {path}, twist={twist})\n', result


def conical_washer(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    inner = positive_mm(row["bore_mm"], "Bore diameter") / 2
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    thickness = positive_mm(row["stock_thickness_mm"], "Stock thickness normal to the cone")
    height_min = positive_mm(row["height_min_mm"], "Minimum free height")
    height_max = positive_mm(row["height_max_mm"], "Maximum free height")
    if not inner < outer or not thickness < height_min <= height_max:
        raise ValueError("The free height and diameters must accommodate a conical section")
    height = (height_min + height_max) / 2
    span = outer - inner
    # Solve h = rise + thickness * hypot(1, rise / span).
    height_difference = (height - thickness) * (height + thickness)
    rise = height_difference / (height + thickness * math.hypot(1, math.sqrt(height_difference) / span))
    axial = height - rise
    profile = [(outer, 0), (outer, axial), (inner, height), (inner, rise), (outer, 0)]
    result.update(bore_mm=2 * inner, outside_diameter_mm=2 * outer, stock_thickness_mm=thickness,
                  free_height_mm=height, free_height_limits_mm=[height_min, height_max],
                  cone_slope_deg=math.degrees(math.atan2(rise, span)), material=row["material"],
                  surface_finish=row["surface_finish"],
                  datum="Outer bearing edge Z = 0 mm, inner edge raised in +Z",
                  representation="Conical spring washer in the free state, with parallel conical faces and sharp edges")
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def bearing_locknut(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    thread = positive_mm(row["thread_diameter_mm"], "Nominal thread diameter")
    pitch = positive_mm(row["thread_pitch_mm"], "Thread pitch")
    face = positive_mm(row["clamp_face_diameter_mm"], "Clamp face diameter") / 2
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    height = positive_mm(row["width_mm"], "Axial width")
    slot_width = positive_mm(row["slot_width_mm"], "Slot width")
    slot_depth = positive_mm(row["slot_depth_mm"], "Slot depth")
    with_clip = standard == CLIP_LOCKNUT_STANDARD
    bore = thread / 2 - (pitch / 4 if with_clip else 3 * math.sqrt(3) * pitch / 16)
    floor = outer - slot_depth
    chamfer_height = (outer - face) * math.tan(math.radians(30))
    if not 0 < bore < thread / 2 < face < outer or not 0 < chamfer_height < height:
        raise ValueError("The bore, clamp face and outside diameter must fit within the nut section")
    slot_count = 8 if with_clip else 4
    if floor <= thread / 2 or slot_width / 2 >= floor or math.hypot(floor, slot_width / 2) >= outer:
        raise ValueError("The locating slots must fit within the outer rim")

    section = [(bore, 0), (outer, 0), (outer, height - chamfer_height), (face, height), (bore, height), (bore, 0)]
    segments = 160 if with_clip else 120
    script = f'units("mm")\ncomponent = revolve({section}, segs={segments})'
    cutter_span = 2 * slot_depth
    angles = range(0, 360, 360 // slot_count)
    for angle in angles:
        script += (f" | cut(box({cutter_span}, {slot_width}, {3 * height}, z0={-height})"
                   f" | move({floor + cutter_span / 2},0,0) | rot(0,0,{angle}))")
    result.update(thread_diameter_mm=thread, thread_pitch_mm=pitch, bore_mm=2 * bore,
                  outside_diameter_mm=2 * outer, clamp_face_diameter_mm=2 * face,
                  width_mm=height, slot_width_mm=slot_width, slot_depth_mm=slot_depth,
                  slot_count=slot_count, chamfer_deg=30,
                  datum="Back face Z = 0 mm, clamp face along +Z, one slot centered on +X")
    if with_clip:
        hole_circle = positive_mm(row["clip_hole_circle_mm"], "Clip-hole pitch diameter") / 2
        hole_diameter = positive_mm(row["clip_thread_diameter_mm"], "Clip thread diameter")
        hole_pitch = positive_mm(row["clip_thread_pitch_mm"], "Clip thread pitch")
        hole_depth = positive_mm(row["clip_thread_length_mm"], "Usable clip thread length")
        hole_radius = hole_diameter / 2 - 3 * math.sqrt(3) * hole_pitch / 16
        if (not 0 < hole_radius or not thread / 2 < hole_circle - hole_radius
                or hole_circle + hole_radius >= floor or hole_depth >= height):
            raise ValueError("The blind clip-hole envelopes must fit between the bore and the slot floors")
        for angle in angles:
            script += (f" | cut(cyl({hole_radius},{hole_depth + 1},segs=32,z0=-1)"
                       f" | move({hole_circle},0,0) | rot(0,0,{angle}))")
        result.update(clip_hole_count=8, clip_hole_circle_mm=2 * hole_circle,
                      clip_thread_diameter_mm=hole_diameter, clip_thread_pitch_mm=hole_pitch,
                      clip_thread_length_mm=hole_depth, clip_hole_envelope_mm=2 * hole_radius,
                      mating_clip=row["mating_clip"],
                      representation="Eight-slot HM bearing locknut with pitch-diameter envelopes and flat-bottom blind clip holes")
    else:
        result.update(mating_lockwasher=row["mating_lockwasher"],
                      representation="Four-slot KM bearing locknut with a smooth pitch-diameter thread envelope")
    return script + "\n", result


def bearing_locking_clip(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    width = positive_mm(row["width_mm"], "Clip width")
    span = positive_mm(row["inside_span_mm"], "Inside span between legs")
    length = positive_mm(row["axial_height_mm"], "Axial height")
    hole = positive_mm(row["hole_diameter_mm"], "Bolt hole diameter")
    stock = positive_mm(row["thickness_mm"], "Sheet thickness")
    if stock >= length or hole >= min(width, span):
        raise ValueError("The clip needs projecting legs and a bolt hole within its web")

    inner = span / 2
    outer = inner + stock
    # Each outer quarter circle ends at the square inner bend, keeping the
    # axial and transverse dimensions of the straight web and legs exact.
    arc = [(stock - stock * math.sin(math.pi * index / 16),
            inner + stock * math.cos(math.pi * index / 16)) for index in range(9)]
    profile = ([(length, outer)] + arc + [(x, -y) for x, y in reversed(arc)]
               + [(length, -outer), (length, -inner), (stock, -inner), (stock, inner), (length, inner)])
    script = (
        'units("mm")\n'
        f"component = extrude2d({profile}, {-width / 2}, {width / 2})"
        f" | cut(cyl({hole / 2}, {stock + 2}, segs=64, z0=0) | rot(0,90,0) | move(-1,0,0))\n"
    )
    result.update(width_mm=width, inside_span_mm=span, overall_span_mm=2 * outer,
                  axial_height_mm=length, hole_diameter_mm=hole, thickness_mm=stock,
                  mating_locknut=row["mating_locknut"], clip_bolt=row["clip_bolt"],
                  datum="Web outside face X = 0 mm, legs along +X, bolt axis centred on Y = Z = 0 mm",
                  representation="C-section MS bearing locking clip with plain bolt clearance hole and idealized bends")
    return script, result


def bearing_lockwasher(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    bore = positive_mm(row["bore_mm"], "Bore diameter") / 2
    root = positive_mm(row["outer_tab_root_diameter_mm"], "Outer-tab root diameter") / 2
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    thickness = positive_mm(row["thickness_mm"], "Sheet thickness")
    inner_width = positive_mm(row["inner_tab_width_mm"], "Inner-tab width")
    outer_width = positive_mm(row["outer_tab_width_mm"], "Outer-tab width")
    inside_span = positive_mm(row["inner_tab_clear_span_mm"], "Clear span under inner tab")
    angle = row["outer_tab_angle_deg"]
    count = row["outer_tab_count"]
    if angle != 25 or type(count) is not int or count < 3 or count % 2 == 0:
        raise ValueError("An MB lockwasher requires 25-degree outer tabs in an odd count")
    inner_tip = inside_span - bore
    if not 0 < inner_tip < bore < root < outer or math.hypot(inner_tip, inner_width / 2) >= bore:
        raise ValueError("The bore, inward tab and outer diameter must fit within the washer")
    half_width = outer_width / 2
    if half_width >= root * math.sin(math.pi / count):
        raise ValueError("The outer tabs must fit between adjacent bend lines")

    hinge = root
    tip = math.sqrt(outer ** 2 - half_width ** 2)
    slope = math.radians(angle)
    rise = (tip - hinge) * math.tan(slope)
    start = hinge - thickness
    if start <= bore or tip - thickness * math.sin(slope) <= hinge:
        raise ValueError("The outer tabs require room for their thickness and bend")
    # Include a short overlap inside the ring so the tab exports as one solid.
    # The tab section uses -Z before rotation about X.
    tab = [(start, -thickness / 10), (hinge, 0), (tip, -rise),
           (tip - thickness * math.sin(slope), -rise - thickness * math.cos(slope)),
           (hinge - thickness * math.tan(slope / 2), -thickness), (start, -9 * thickness / 10)]
    inner_end = bore + (root - bore) / 2
    segments = 2 * count * math.ceil(60 / count)
    script = (
        'units("mm")\n'
        f"component = cyl({root},{thickness},segs={segments},z0=0)"
        f" | cut(cyl({bore},{3 * thickness},segs={segments},z0={-thickness}))"
        f" | union(box({inner_end - inner_tip},{inner_width},{thickness},z0=0)"
        f" | move({(inner_tip + inner_end) / 2},0,0))"
    )
    for index in range(count):
        phase = (index + 0.5) * 360 / count
        script += (f" | union(extrude2d({tab},{-half_width},{half_width})"
                   f" | rot(-90,0,0) | rot(0,0,{phase}))")
    result.update(bore_mm=2 * bore, outer_tab_root_diameter_mm=2 * root, outside_diameter_mm=2 * outer,
                  thickness_mm=thickness, inner_tab_width_mm=inner_width, outer_tab_width_mm=outer_width,
                  inner_tab_clear_span_mm=inside_span, outer_tab_count=count, outer_tab_angle_deg=angle,
                  mating_locknut=row["mating_locknut"],
                  datum="Flat ring underside Z = 0 mm, inner tab on +X, outer tabs inclined toward +Z",
                  representation="Free-state MB bearing lockwasher with a straight inner tab and idealized outer bends")
    return script + "\n", result


def disc_spring(dimensions, size, standard, deflection):
    row, result = sourced_row(dimensions, standard, size)
    inner = positive_mm(row["bore_mm"], "Spring bore diameter") / 2
    outer = positive_mm(row["outside_diameter_mm"], "Spring outside diameter") / 2
    free_height = positive_mm(row["free_height_mm"], "Free spring height")
    with_flats = row["group"] == "3"
    if with_flats:
        nominal = positive_mm(row["nominal_stock_thickness_mm"], "Nominal stock thickness")
        thickness = positive_mm(row["reduced_stock_thickness_mm"], "Reduced thickness normal to the cone")
        nominal_cone = positive_mm(row["nominal_cone_height_mm"], "Nominal cone height")
        flats = positive_mm(row["contact_flat_width_mm"], "Contact flat width")
        if not thickness < nominal or not math.isclose(free_height, nominal + nominal_cone, abs_tol=1e-8):
            raise ValueError("The reduced thickness and nominal cone height must fit the free height")
        travel = free_height - thickness
        representation = "Disc spring with opposed annular contact flats, reduced stock thickness and geometric deflection"
        result.update(nominal_stock_thickness_mm=nominal, reduced_stock_thickness_mm=thickness,
                      nominal_cone_height_mm=nominal_cone, contact_flat_width_mm=flats)
    else:
        thickness = positive_mm(row["stock_thickness_mm"], "Thickness normal to the cone")
        travel = positive_mm(row["cone_height_mm"], "Free cone height")
        flats = 0.0
        representation = "Disc spring with parallel conical faces, sharp edges and geometric deflection"
    span = outer - inner - 2 * flats
    if not thickness < free_height < span or not math.isclose(free_height, thickness + travel, abs_tol=1e-8):
        raise ValueError("The disc spring requires consistent thickness, diameters and cone height")
    if math.isclose(deflection, travel, rel_tol=0, abs_tol=1e-12):
        deflection = travel
    if not math.isfinite(deflection) or not 0 <= deflection <= travel:
        raise ValueError(f"Disc spring deflection must be between 0 and {travel:g} mm")

    height = thickness + (travel - deflection)
    slope = 0.0
    if deflection < travel:
        # The end faces are normal to the cone. Depth and radial offset follow
        # from resolving the normal stock thickness into axial and radial components.
        lower, upper = 0.0, math.pi / 4
        for _ in range(48):
            slope = (lower + upper) / 2
            offset = thickness * math.sin(slope)
            estimated = (span - offset) * math.tan(slope) + thickness * math.cos(slope)
            if estimated < height:
                lower = slope
            else:
                upper = slope
    radial_offset = thickness * math.sin(slope)
    axial_thickness = thickness * math.cos(slope)
    if with_flats and slope > 0:
        lower_break = outer - radial_offset - flats
        upper_break = inner + radial_offset + flats
        gradient = math.tan(slope)
        profile = [(outer - radial_offset, 0), (outer, height - gradient * (outer - upper_break)),
                   (upper_break, height), (inner + radial_offset, height),
                   (inner, gradient * (lower_break - inner)), (lower_break, 0),
                   (outer - radial_offset, 0)]
    else:
        profile = [(outer - radial_offset, 0), (outer, axial_thickness),
                   (inner + radial_offset, height), (inner, height - axial_thickness),
                   (outer - radial_offset, 0)]
    result.update(bore_mm=2 * inner, outside_diameter_mm=2 * outer, stock_thickness_mm=thickness,
                  free_height_mm=free_height, cone_height_mm=travel, overall_height_mm=height,
                  deflection_mm=deflection, cone_slope_deg=math.degrees(slope),
                  series=row["series"], article_number=row["article_number"], manufacturing_group=row["group"],
                  material="Spring steel", datum="Lower outer bearing edge Z = 0 mm, inner edge raised in +Z",
                  representation=representation)
    return f'units("mm")\ncomponent = revolve({profile}, segs=120)\n', result


def tooth_washer(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    bore = positive_number(row["bore_in"], "Bore (in)") * MM_PER_INCH
    outside = positive_number(row["outside_diameter_in"], "Outside diameter (in)") * MM_PER_INCH
    thickness = positive_number(row["thickness_in"], "Stock thickness (in)") * MM_PER_INCH
    count = row["cad_tooth_count"]
    if type(count) is not int or not 6 <= count <= 32 or outside <= bore:
        raise ValueError("Expected 6 to 32 teeth and an outside diameter larger than the bore")
    twist = positive_number(row["cad_twist_deg"], "Tooth twist (degrees)")
    if twist >= 45:
        raise ValueError("The selected tooth twist must be less than 45 degrees")

    inner, outer = bore / 2, outside / 2
    span = outer - inner
    rim_inner, rim_outer, form = {
        INTERNAL_TOOTH_WASHER_DRAWING: (inner + span / 2, outer, "Internal"),
        EXTERNAL_TOOTH_WASHER_DRAWING: (inner, outer - span / 2, "External"),
        DUAL_TOOTH_WASHER_DRAWING: (inner + span / 3, outer - span / 3, "Internal and external"),
    }[standard]
    root_overlap = (rim_outer - rim_inner) / 4
    teeth = ""
    if rim_inner > inner:
        width = 0.45 * math.tau * inner / count
        teeth += washer_teeth(rim_inner + root_overlap, inner, width, thickness, twist, count, 0)
        result["cad_internal_tooth_width_mm"] = width
    if rim_outer < outer:
        width = 0.45 * math.tau * rim_outer / count
        angle = math.radians(twist)
        # Set the farthest corner of the twisted tip on the outside diameter.
        tangent_extent = (width * math.cos(angle) + thickness * math.sin(angle)) / 2
        if math.hypot(rim_outer, tangent_extent) >= outer:
            raise ValueError("The chosen tooth section must fit inside the outside diameter")
        tip = math.sqrt(outer ** 2 - tangent_extent ** 2)
        phase = 180 / count if rim_inner > inner else 0
        teeth += washer_teeth(rim_outer - root_overlap, tip, width, thickness, twist, count, phase)
        result["cad_external_tooth_width_mm"] = width
    result.update(bore_mm=bore, outside_diameter_mm=outside, thickness_mm=thickness,
                  cad_tooth_count=count, cad_twist_deg=twist,
                  material=row["material"], surface_finish=row["surface_finish"],
                  datum="Flat rim midplane Z = 0 mm",
                  representation=f"{form} tooth lock washer with uniformly twisted teeth of selected geometry")
    return (
        'units("mm")\n'
        f"component = cyl({rim_outer}, {thickness}, segs=96, z0={-thickness / 2})"
        f" | cut(cyl({rim_inner}, {thickness + 2}, segs=96, z0={-thickness / 2 - 1}))"
        f"{teeth}\n"
    ), result


def washer_teeth(start, tip, width, thickness, twist, count, phase):
    section = [(-width / 2, -thickness / 2), (width / 2, -thickness / 2),
               (width / 2, thickness / 2), (-width / 2, thickness / 2)]
    path = [(start + (tip - start) * i / 6, 0, 0) for i in range(7)]
    tooth = f"sweep({section}, {path}, twist={twist})"
    return "".join(f" | union({tooth} | rot(0,0,{phase + 360 * i / count}))" for i in range(count))


def precision_dowel(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    length = positive_number(row["length_in"], "Pin length (in)") * MM_PER_INCH
    diameter = positive_number(row["diameter_in"], "Actual pin diameter (in)") * MM_PER_INCH
    radius = diameter / 2
    crown = positive_number(row["crown_radius_in"], "End crown radius (in)") * MM_PER_INCH
    point = positive_number(row["point_diameter_in"], "Lead-in point diameter (in)") * MM_PER_INCH / 2
    angle = positive_number(row["point_angle_deg"], "Lead-in angle (deg)")
    if crown >= radius or point >= radius or angle >= 90:
        raise ValueError("Both pin end treatments must fit within the shank diameter")
    lead = (radius - point) / math.tan(math.radians(angle))
    if crown + lead >= length:
        raise ValueError("Both pin end treatments must fit the length")
    profile = [(radius - crown + crown * math.sin(math.pi / 2 * step / 16),
                crown * (1 - math.cos(math.pi / 2 * step / 16)))
               for step in range(17)]
    profile.extend([(radius,length - lead), (point,length)])
    result.update(length_mm=length, diameter_mm=diameter, point_diameter_mm=2 * point,
                  crown_radius_mm=crown, point_angle_deg=angle, material=row["material"],
                  surface_finish=row["surface_finish"],
                  datum="Rounded end face Z = 0 mm, tapered lead-in along +Z",
                  representation="Straight precision dowel with rounded crown and flat tapered lead-in")
    return f'units("mm")\ncomponent = revolve({profile}, segs=64)\n', result


def aircraft_locknut(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    height = positive_number(row["height_in"], "Overall height (in)") * MM_PER_INCH
    flats = positive_number(row["flats_in"], "Width across flats (in)") * MM_PER_INCH
    ring = positive_number(row["ring_diameter_in"], "Ring base diameter (in)") * MM_PER_INCH / 2
    ring_height = positive_number(row["cad_ring_height_in"], "CAD ring height (in)") * MM_PER_INCH
    transition = positive_number(row["cad_transition_in"], "CAD shoulder height (in)") * MM_PER_INCH
    bore = positive_number(row["cad_bore_in"], "CAD thread bore (in)") * MM_PER_INCH / 2
    mouth = positive_number(row["entrance_diameter_in"], "Bore relief diameter (in)") * MM_PER_INCH / 2
    relief = positive_number(row["relief_depth_in"], "Bore relief depth (in)") * MM_PER_INCH
    if not bore < mouth < flats / 2 < flats / math.sqrt(3) < ring:
        raise ValueError("The ring base and hex must fit around the relieved bore")
    if not relief < ring_height < ring_height + transition < height:
        raise ValueError("The shoulder and bore relief must fit within the nut height")
    base = [(ring,0), (ring,ring_height), (flats / 2,ring_height + transition)]
    tool = [(mouth,-1), (mouth,0), (bore,relief), (bore,height + 1)]
    script = (
        'units("mm")\n'
        f"component = revolve({base}, segs=64)"
        f" | union(cyl({flats / math.sqrt(3)}, {height - ring_height}, segs=6, z0={ring_height}))"
        f" | cut(revolve({tool}, segs=64))\n"
    )
    result.update(height_mm=height, across_flats_mm=flats, ring_diameter_mm=2 * ring,
                  ring_height_mm=ring_height, transition_mm=transition, bore_mm=2 * bore,
                  entrance_diameter_mm=2 * mouth, relief_depth_mm=relief, thread_class=row["thread_class"],
                  material=row["material"], surface_finish=row["surface_finish"],
                  datum="Ring base bearing face Z = 0 mm",
                  representation="Reduced-height aircraft locknut envelope with ring base and relieved bore")
    return script, result


def nutplate(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    dimensions_mm = {
        key: positive_number(row[f"{key}_in"], f"{key.replace('_', ' ')} (in)") * MM_PER_INCH
        for key in ("length", "width", "lug_width", "height", "base_thickness", "hole_pitch",
                    "rivet_hole", "boss_diameter", "cad_bore", "cad_corner")
    }
    length, width, lug = (dimensions_mm[key] for key in ("length", "width", "lug_width"))
    height, base = (dimensions_mm[key] for key in ("height", "base_thickness"))
    pitch, hole = (dimensions_mm[key] for key in ("hole_pitch", "rivet_hole"))
    boss, bore, corner = (dimensions_mm[key] for key in ("boss_diameter", "cad_bore", "cad_corner"))
    if not bore < boss < width or not hole < lug < width or base >= height:
        raise ValueError("The boss and mounting holes must fit the nutplate")
    if boss + hole >= pitch or pitch + hole >= length or 2 * corner >= lug:
        raise ValueError("The mounting holes and corner radii must fit the lugs")
    x, y = length / 2, width / 2
    h, g = pitch / 2, lug / 2
    b = boss / 2
    vertices = [(-x,-g), (-h,-g), (-b,-y), (b,-y), (h,-g), (x,-g),
                (x,g), (h,g), (b,y), (-b,y), (-h,g), (-x,g)]
    profile = filleted_outline(vertices, [corner] * len(vertices))
    script = (
        'units("mm")\n'
        f"component = extrude2d({profile}, 0, {base})"
        f" | union(cyl({boss / 2}, {height - base / 2}, segs=64, z0={base / 2}))"
        f" | cut(cyl({bore / 2}, {height + 2}, segs=64, z0=-1))"
    )
    for lug_center in (-h, h):
        script += f" | cut(cyl({hole / 2}, {base + 2}, segs=48, z0=-1) | move({lug_center},0,0))"
    result.update({f"{key}_mm": value for key, value in dimensions_mm.items()},
                  thread_class=row["thread_class"], material=row["material"], surface_finish=row["surface_finish"],
                  datum="Mounting face Z = 0 mm, rivet hole line along X",
                  representation="Fixed two-lug aircraft nutplate with a smooth center bore and two plain rivet holes")
    return script + "\n", result


def fixed_nutplate(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    corner = standard == CORNER_NUTPLATE_DRAWING
    mm = {
        key: positive_number(row[f"{key}_in"], f"{key.replace('_', ' ')} (in)") * MM_PER_INCH
        for key in ("span_max", "height", "base_thickness", "rivet_offset", "rivet_hole",
                    "lug_radius", "boss_radius", "cad_bore")
    }
    offset, hole, lug, boss = (mm[key] for key in ("rivet_offset", "rivet_hole", "lug_radius", "boss_radius"))
    height, base, bore = (mm[key] for key in ("height", "base_thickness", "cad_bore"))
    boss_wall = boss - 0.001 * MM_PER_INCH
    span = boss + offset + lug if corner else 2 * (offset + lug)
    if not (hole / 2 < lug < boss < offset - hole / 2 and bore / 2 < boss_wall
            and base < height and span <= mm["span_max"]):
        raise ValueError("The boss and rivet lugs must fit the fixed nutplate envelope")

    tangent = math.acos((boss - lug) / offset)
    def arc(radius, x, y, start, end):
        points = []
        for step in range(65):
            angle = start + (end - start) * step / 64
            points.append((x + radius * math.cos(angle), y + radius * math.sin(angle)))
        return points

    if corner:
        junction = boss / (math.sin(tangent) + math.cos(tangent))
        outline = (
            arc(lug, offset, 0, -tangent, tangent)
            + [(junction, junction)]
            + arc(lug, 0, offset, math.pi / 2 - tangent, math.pi / 2 + tangent)
            + arc(boss, 0, 0, math.pi / 2 + tangent, math.tau - tangent)
        )
        rivets = ((offset, 0), (0, offset))
        pitch = math.sqrt(2) * offset
        layout = "rivet holes on +X and +Y"
        form = "corner"
    else:
        outline = (
            arc(lug, offset, 0, -tangent, tangent)
            + arc(boss, 0, 0, tangent, math.pi - tangent)
            + arc(lug, -offset, 0, math.pi - tangent, math.pi + tangent)
            + arc(boss, 0, 0, math.pi + tangent, math.tau - tangent)
        )
        rivets = ((offset, 0), (-offset, 0))
        pitch = 2 * offset
        layout = "rivet hole line along X"
        form = "reduced-spacing two-lug"
    script = (
        'units("mm")\n'
        f"component = extrude2d({outline}, 0, {base})"
        f" | union(cyl({boss_wall}, {height - base / 2}, segs=64, z0={base / 2}))"
    )
    entry, depth = None, None
    rivet_tool = f"cyl({hole / 2}, {base + 2}, segs=64, z0=-1)"
    if row["countersunk"]:
        entry = positive_number(row["rivet_entry_diameter_in"], "Rivet entry diameter (in)") * MM_PER_INCH
        slope = math.tan(math.radians(50))
        depth = (entry - hole) / (2 * slope)
        if not 0 < depth < base or entry / 2 >= lug:
            raise ValueError("The 100-degree countersinks must fit the mounting base")
        profile = [(0, -1), (entry / 2 + slope, -1), (hole / 2, depth),
                   (hole / 2, base + 1), (0, base + 1), (0, -1)]
        rivet_tool = f"revolve({profile}, segs=64)"
    for x, y in rivets:
        script += f" | cut({rivet_tool} | move({x},{y},0))"
    relief, relief_depth = None, None
    thread_tool = f"cyl({bore / 2}, {height + 2}, segs=64, z0=-1)"
    if row["counterbore_in"] is not None:
        relief = positive_number(row["counterbore_in"], "Counterbore diameter (in)") * MM_PER_INCH
        relief_depth = positive_number(row["counterbore_depth_in"], "Counterbore depth (in)") * MM_PER_INCH
        if not bore < relief < boss_wall * 2 or relief_depth >= height:
            raise ValueError("The counterbore must fit the nut boss")
        profile = [(0, -1), (relief / 2, -1), (relief / 2, relief_depth),
                   (bore / 2, relief_depth), (bore / 2, height + 1), (0, height + 1), (0, -1)]
        thread_tool = f"revolve({profile}, segs=64)"
    thread_entry = None
    if row.get("thread_entry_in") is not None:
        thread_entry = positive_number(row["thread_entry_in"], "Thread entry diameter (in)") * MM_PER_INCH
        entry_depth = (thread_entry - bore) / 2
        if not bore < thread_entry < boss_wall * 2 or not 0 < entry_depth < height:
            raise ValueError("The thread entry countersink must fit the nut boss")
        profile = [(0, -1), (thread_entry / 2 + 1, -1), (bore / 2, entry_depth),
                   (bore / 2, height + 1), (0, height + 1), (0, -1)]
        thread_tool = f"revolve({profile}, segs=64)"
    script += f" | cut({thread_tool})"
    result.update(
        {f"{key}_mm": value for key, value in mm.items()},
        span_mm=span, rivet_pitch_mm=pitch,
        rivet_entry_diameter_mm=entry, countersink_depth_mm=depth, counterbore_mm=relief,
        counterbore_depth_mm=relief_depth, thread_class=row["thread_class"],
        material=row["material"], dry_film_lubricant=row["dry_film_lubricant"],
        datum=f"Mounting face Z = 0 mm, thread axis at origin, {layout}",
        representation=f"Fixed {form} aircraft nutplate with a smooth fit bore and two mounting holes",
    )
    if thread_entry is not None:
        result["thread_entry_diameter_mm"] = thread_entry
    return script + "\n", result


def key_locked_insert(dimensions, size, standard):
    prefix = standard[:-1]
    designation = re.fullmatch(rf"{prefix}(-|CA|A|QX)(\d{{3}})(LM|L)?", size)
    if designation is None:
        raise ValueError(f"Expected a {prefix} part designation, got {size}")
    material_code, dash, lock = designation.groups()
    row, result = sourced_row(dimensions, standard, dash)
    outside, bore, entrance, key_span, projection = (
        positive_number(row[f"{key}_in"], f"{key.replace('_', ' ')} (in)")
        for key in ("major", "cad_bore", "entry", "key_span", "key_projection")
    )
    nominal_minor = row.get("locked_minor_in", row["minor_in"]) if lock else row["minor_in"]
    root = positive_number(nominal_minor, "External minor diameter (in)")
    nominal_length = row.get("locked_length_in", row["length_in"]) if lock else row["length_in"]
    length = positive_number(nominal_length, "Body length (in)")
    miniature = row["shoulder_in"] is not None
    key_width = row["cad_miniature_key_width_in"] if miniature else row["key_width_in"]
    key_radial = row["cad_miniature_key_radial_in"] if miniature else row["key_radial_in"]
    radius = outside / 2
    key_inner = key_span / 2
    if not bore < entrance < root < outside or not entrance / 2 < key_inner < radius:
        raise ValueError("The bore, external diameter and key span must fit the insert body")

    if miniature:
        shoulder = length - row["shoulder_in"]
        end_radius = root / 2
        lead = 0.003
        outer = [(end_radius, 0), (end_radius, shoulder),
                 (radius, shoulder + radius - end_radius), (radius, length - lead),
                 (radius - lead, length)]
        inner = [(entrance / 2, length), (bore / 2, length - lead),
                 (bore / 2, lead), (entrance / 2, 0)]
        lock_depth = row["shoulder_in"] + shoulder / 2
    else:
        end_radius = row["end_diameter_in"] / 2
        lead = radius - end_radius
        outer = [(end_radius, 0), (radius, lead), (radius, length - lead), (end_radius, length)]
        entry_depth = row["entry_depth_in"]
        inner = [(entrance / 2, length), (entrance / 2, length - entry_depth),
                 (bore / 2, length - entry_depth - (entrance - bore) / 2), (bore / 2, 0)]
        lock_depth = row["lock_depth_in"]
    if outer[2][1] >= length or outer[-2][1] <= outer[-3][1] or inner[1][1] <= inner[2][1]:
        raise ValueError("The end profiles must fit the insert length")

    body = f"insert_body = revolve({outer + inner + outer[:1]}, segs=96)"
    if lock:
        z = length - lock_depth
        # Opposed flats identify the locking region without prescribing a thread deformation.
        relief = min(0.010, (radius - entrance / 2) / 3)
        cutter = f"box({2 * relief}, {outside}, 0.025, z0={z - 0.0125})"
        body += f" | cut({cutter} | move({radius},0,0)) | cut({cutter} | move({-radius},0,0))"
    two_key_limit = 0.190 if standard == EXTRA_HEAVY_KEY_LOCKED_INSERT_DRAWING else 0.250
    count = 2 if row["internal_major_in"] <= two_key_limit else 4
    engagement = min(length * 0.40, 0.060)
    clearance = 0.001
    cutter_end = max(radius, key_inner + key_radial) + clearance
    slot_width = key_width * 0.65 + 2 * clearance
    slot_length = cutter_end - key_inner + clearance
    keys = []
    for index in range(count):
        rotation = f" | rot(0,0,{360 * index / count:g})"
        body += (f" | cut(box({slot_length}, {slot_width}, {engagement + 0.010}, "
                 f"z0={length - engagement - clearance})"
                 f" | move({cutter_end - slot_length / 2},0,0){rotation})")
        center = key_inner + key_radial / 2
        keys.append(
            f"locking_key_{index + 1} = box({key_radial}, {key_width * 0.65}, {engagement + 0.002}, "
            f"z0={length - engagement}) | union(box({key_radial}, {key_width}, {projection}, z0={length}))"
            f" | move({center},0,0){rotation}"
        )
    material, finish = KEY_LOCKED_INSERT_MATERIALS[material_code]
    form = "Miniature" if miniature else row.get("form", "Lightweight")
    result.update(
        size=size, form=form, body_length_in=length,
        external_major_in=outside, external_minor_in=root, internal_entry_in=entrance,
        internal_thread=row["internal_thread"], external_thread=row["external_thread"],
        material=material, surface_finish=finish, key_material="CRES 302", key_count=count,
        key_projection_in=projection, key_width_in=key_width, key_radial_in=key_radial,
        key_inner_span_in=key_span, internal_lock=KEY_LOCKED_INSERT_LOCKS[lock or ""],
        lock_center_from_top_in=lock_depth if lock else None,
        datum="Insert body lower face Z = 0 in, drive-in keys projecting above the upper face",
        representation="Key-locked threaded insert envelope with separate keys and smooth thread surfaces",
    )
    return 'units("in")\n' + "\n".join([body, *keys]) + "\n", result


def helical_insert(dimensions, size, standard):
    locking = standard == LOCKING_HELICAL_INSERT_DRAWING
    suffix = size[-1:] if locking and size[-1:] in ("L", "P") else ""
    base_size = size.removesuffix(suffix)
    row, result = sourced_row(dimensions, standard, base_size)
    outside, first, tang, radial, axial = (
        positive_number(row[f"{key}_in"], f"{key.replace('_', ' ')} (in)")
        for key in ("free_diameter", "first_coil_diameter", "tang_extent", "wire_radial", "wire_axial")
    )
    nominal_pitch = 1 / positive_number(row["threads_per_in"], "Threads per inch")
    coils = positive_number(row["free_coils"], "Number of free coils")
    counted_from = math.radians(row["coil_count_start_deg"])
    angle = math.tau * coils + counted_from
    half_radial, half_axial = radial / 2, axial / 2
    radius = (outside - radial) / 2
    first_radius = (first - radial) / 2
    bend = first_radius * 0.62
    tang_end = first / 2 - tang
    flat = half_axial - half_radial * math.tan(math.pi / 6)
    if not (radius > half_radial and first_radius > bend > half_radial and flat > 0
            and tang_end < first_radius - bend):
        raise ValueError("The wire and tang must fit inside the coil")

    lead_steps = 12
    path = [(tang_end, -bend, 0)]
    for step in range(lead_steps + 1):
        a = -math.pi / 2 + math.pi * step / (2 * lead_steps)
        path.append((first_radius - bend + bend * math.cos(a), bend * math.sin(a), 0))
    free_pitch = max(nominal_pitch, 1.08 * axial)
    available_steps = 253 - lead_steps
    steps = min(available_steps, math.ceil(angle / math.tau * 36))
    angles = [angle * step / steps for step in range(1, steps + 1)]
    if locking:
        sides = row["grip_sides"]
        grip_center = math.tau * row["grip_center_coils"]
        half_grip = math.pi * row["grip_coils"]
        if not (3 <= sides <= 12 and 0 < grip_center - half_grip < grip_center + half_grip < angle):
            raise ValueError("The grip coils must fit inside the helical insert")
        # Include the lock polygon vertices and side midpoints in the sampling.
        spacing = math.pi / sides
        polygon_depth = 1 - math.cos(spacing)
        grip_depth = min(radial * 0.12, radius * polygon_depth)
        grip_start, grip_end = grip_center - half_grip, grip_center + half_grip
        clearance_angle = 0.09
        grip_points = {grip_start, grip_end}
        grip_points.update(
            step * spacing
            for step in range(math.ceil((grip_start + clearance_angle) / spacing),
                              math.floor((grip_end - clearance_angle) / spacing) + 1)
        )
        uniform_steps = min(steps, available_steps - len(grip_points))
        uniform = (angle * step / uniform_steps for step in range(1, uniform_steps + 1))
        angles = sorted(grip_points | {
            a for a in uniform if all(abs(a - p) > clearance_angle for p in grip_points)
        })
    transition_end = math.radians(210)
    for a in angles:
        lead = min(a / transition_end, 1)
        r = first_radius + (radius - first_radius) * lead * lead * (3 - 2 * lead)
        if locking:
            blend = min(1, max(0, (half_grip - abs(a - grip_center)) / (math.pi / 4)))
            local = (a % (2 * spacing)) - spacing
            r -= grip_depth * blend * (1 - math.cos(spacing) / math.cos(local)) / polygon_depth
        path.append((r * math.cos(a), r * math.sin(a), free_pitch * a / math.tau))
    twist = math.degrees(free_pitch * (angle / math.tau) / math.hypot(radius, free_pitch / math.tau))
    twist *= (len(path) - 1) / len(angles)
    section = [(-half_radial, -flat), (0, -half_axial), (half_radial, -flat),
               (half_radial, flat), (0, half_axial), (-half_radial, flat)]
    result.update(
        thread=row["thread"], nominal_insert_length_in=row["nominal_length_in"],
        nominal_thread_pitch_in=nominal_pitch, cad_free_pitch_in=free_pitch, free_coils=coils,
        coil_count_start_deg=row["coil_count_start_deg"], wire_radial_in=radial, wire_axial_in=axial,
        free_diameter_in=outside, first_coil_diameter_in=first, tang_extent_in=tang,
        material="Corrosion-resistant steel", circumferential_segments_per_turn=len(angles) * math.tau / angle,
        datum="Coil axis along Z, drive tang centerline in the XY plane",
        representation="Free-running helical threaded insert with a simplified 60-degree wire section and integral drive tang",
    )
    if locking:
        result.update(
            size=size, grip_sides=sides, grip_coils=row["grip_coils"], grip_center_coils=row["grip_center_coils"],
            cad_grip_depth_in=grip_depth,
            surface_finish=LOCKING_HELICAL_FINISHES[suffix],
            representation="Screw-locking helical insert with a simplified polygonal grip zone and integral drive tang",
        )
    return f'units("in")\ncomponent = sweep({section}, {path}, twist={twist})\n', result


def floating_nutplate(dimensions, size, standard, float_x, float_y):
    row, result = sourced_row(dimensions, standard, size)
    one_lug = standard == ONE_LUG_FLOATING_NUTPLATE_DRAWING
    lateral_travel = 0.030 if one_lug else 0.020
    if not (math.isfinite(float_x) and math.isfinite(float_y)
            and math.hypot(float_x, float_y) <= lateral_travel + 1e-12):
        raise ValueError(f"The modeled nut displacement is limited to {lateral_travel:.3f} in from the cage centre")
    geometry = {key: positive_number(row[f"{key}_in"], f"{key.replace('_', ' ')} (in)")
                for key in ("length", "width", "height", "base_thickness", "hole_pitch",
                            "rivet_hole", "cage_aperture", "thread_major", "cad_thread_bore")}
    length, width, height, base = (geometry[key] for key in ("length", "width", "height", "base_thickness"))
    pitch, hole, aperture = (geometry[key] for key in ("hole_pitch", "rivet_hole", "cage_aperture"))
    relief = row["entrance_relief_in"]
    relief_depth = 0.062 if relief is not None else 0
    thread_bore = geometry["cad_thread_bore"] / 2
    body = (geometry["thread_major"] + (0.022 if one_lug else 0.040)) / 2
    flange = body + (0.064 if one_lug else 0.044)
    rail = 0.010
    wall = width / 2 - rail
    stop_clearance = 0.032 if one_lug else 0.022
    opening = body + stop_clearance
    eyelets = row["eyelets"]
    flange_height, vertical_gap = 0.020, 0.007
    nut_base = base + 0.001
    lip_z = base + flange_height + vertical_gap
    lip_top = lip_z + rail
    if not (body + lateral_travel < opening < flange - lateral_travel < flange + lateral_travel < wall
            and max(lip_top, nut_base + relief_depth) < height and aperture / 2 < flange
            and aperture / 2 >= (thread_bore if one_lug else geometry["thread_major"] / 2)
            + lateral_travel - 1e-12):
        raise ValueError("The nut, cage and float clearance must fit the sourced envelope")
    if relief is not None and not thread_bore < relief / 2 < body:
        raise ValueError("The entrance relief must fit inside the captive nut")

    h, x, y = pitch / 2, length / 2, width / 2
    dimple = None
    if one_lug:
        near = positive_number(row["rivet_offset_in"], "Near rivet centre offset")
        tail = positive_number(row["rivet_edge_distance_in"], "Far rivet end distance")
        if row["dimpled"]:
            dimple = positive_number(row["rivet_entry_diameter_in"], "Dimple major diameter") / 2
    else:
        near, tail = h, x - h
    profile, centers, rail_end = floating_nutplate_outline(length, width, pitch, near, tail, hole,
                                                           flange + lateral_travel, one_lug, dimple)
    cage = f"extrude2d({profile}, 0, {base})"
    overlap = 0.002
    for sign in (-1, 1):
        cage += (f" | union(box({2 * rail_end - 0.006},{rail},{lip_top - base + overlap},z0={base - overlap})"
                 f" | move(0,{sign * (wall + rail / 2)},0))")
        cage += (f" | union(box({2 * rail_end - 0.006},{y - opening},{rail},z0={lip_z})"
                 f" | move(0,{sign * (y + opening) / 2},0))")
        cage += (f" | union(box({rail},{body},{flange_height + overlap},z0={base - overlap})"
                 f" | move({sign * (flange + stop_clearance + rail / 2)},0,0))")
    cage += f" | cut(cyl({aperture / 2},{base + 0.02},segs=96,z0=-0.01))"
    eyelet_parts = []
    sleeve, eyelet_rim = hole / 2 + 0.007, hole / 2 + 0.019
    for index, center in enumerate(centers, start=1):
        if dimple is not None:
            cage += floating_nutplate_dimple(hole / 2, dimple, center, height)
            continue
        mount_radius = sleeve + 0.0005 if eyelets else hole / 2
        cage += f" | cut(cyl({mount_radius},{height + 0.02},segs=64,z0=-0.01) | move({center},0,0))"
        if eyelets:
            eyelet_height = positive_number(row["eyelet_height_in"], "Eyelet stack height")
            seat = base * 0.35
            if not base < eyelet_height < height:
                raise ValueError("The eyelets need to fit the cage thickness and assembly height")
            cage += f" | cut(cyl({eyelet_rim + 0.0005},{seat + 0.01},segs=64,z0=-0.01) | move({center},0,0))"
            cage += (f" | cut(cyl({eyelet_rim + 0.0005},{height - base},segs=64,z0={base})"
                     f" | move({center},0,0))")
            eyelet_profile = [(hole / 2,0), (eyelet_rim,0), (eyelet_rim,seat - 0.001),
                              (sleeve,seat - 0.001), (sleeve,eyelet_height - rail),
                              (eyelet_rim,eyelet_height - rail), (eyelet_rim,eyelet_height),
                              (hole / 2,eyelet_height), (hole / 2,0)]
            eyelet_parts.append(f"Rivet_eyelet_{index} = revolve({eyelet_profile}, segs=64) | move({center},0,0)")
    nut_outline = [(flange, nut_base), (flange, nut_base + flange_height), (body, nut_base + flange_height),
                   (body, height), (thread_bore, height), (thread_bore, nut_base + relief_depth)]
    if relief is not None:
        nut_outline.extend(((relief / 2, nut_base + relief_depth), (relief / 2, nut_base)))
    nut_outline.append(nut_outline[0])
    nut = (f"revolve({nut_outline}, segs=96)"
           f" | cut(box(0.01,{2 * flange + 0.02},{flange_height + 0.01},z0={nut_base - 0.005}) | move({flange},0,0))"
           f" | cut(box(0.01,{2 * flange + 0.02},{flange_height + 0.01},z0={nut_base - 0.005}) | move({-flange},0,0))"
           f" | move({float_x},{float_y},0)")
    result.update({f"{key}_in": value for key, value in geometry.items()},
                  thread_class=row["thread_class"], eyelets=eyelets, dry_film_lubricant=row["dry_film_lubricant"],
                  material=f"Steel per {standard}",
                  float_x_in=float_x, float_y_in=float_y, drawing_min_planar_float_in=lateral_travel,
                  entrance_relief_in=relief, entrance_relief_depth_in=relief_depth,
                  cad_nut_body_diameter_in=2*body, cad_nut_flange_diameter_in=2*flange,
                  cad_eyelet_stack_height_in=row.get("eyelet_height_in"), cad_axial_gap_in=vertical_gap,
                  datum="Mounting face Z = 0, rivet hole line along X, cage centered at X = Y = 0",
                  representation="Floating aircraft nutplate with a separate cage, smooth-bore nut and optional eyelets")
    if one_lug:
        result.update(rivet_offset_in=near, rivet_edge_distance_in=tail, dimpled=row["dimpled"],
                      rivet_entry_diameter_in=2 * dimple if dimple is not None else None,
                      datum="Mounting face Z = 0, nut centre at X = Y = 0, both rivet holes on +X",
                      representation="One-lug floating aircraft nutplate with a separate cage and smooth-bore nut")
    return "\n".join(('units("in")', f"Mounting_cage = {cage}", f"Floating_nut = {nut}", *eyelet_parts, "")), result


def floating_nutplate_outline(length, width, pitch, near, tail, hole, moving_flange, one_lug, dimple):
    y = width / 2
    rail_end = (moving_flange + near) / 2
    if not moving_flange < rail_end < near:
        raise ValueError("The retention rails must clear the mounting holes")
    if not one_lug:
        x = length / 2
        lug = min(y, hole / 2 + 0.034)
        eyelet_rim = hole / 2 + 0.019
        if not (near + eyelet_rim < x and eyelet_rim < lug):
            raise ValueError("The eyelets must fit within the plate outline")
        outline = [(-x,-lug), (-near,-lug), (-rail_end,-y), (rail_end,-y), (near,-lug), (x,-lug),
                   (x,lug), (near,lug), (rail_end,y), (-rail_end,y), (-near,lug), (-x,lug)]
        centers = (-near, near)
    else:
        centers = (near, near + pitch)
        x = centers[1] + tail
        left = x - length
        lug = min(y, max(hole / 2, dimple or 0) + 0.035)
        if left >= -moving_flange - 0.005 or (dimple or hole / 2) + 0.014 >= tail:
            raise ValueError("The cage and rivet dimples must fit within the one-lug envelope")
        rail_end = (moving_flange + min(near, -left)) / 2
        outline = [(left,-y), (centers[1],-y), (x,-lug), (x,lug), (centers[1],y), (left,y)]
    return filleted_outline(outline, [0.010] * len(outline)), centers, rail_end


def floating_nutplate_dimple(hole, mouth, center, height):
    slope = math.tan(math.radians(50))
    depth = (mouth - hole) / slope
    if not 0 < depth < height - 0.008:
        raise ValueError("The dimple must fit below the assembly height")
    wall = 0.012
    boss = [(0,0), (mouth + wall,0), (hole + wall,depth),
            (hole + wall,depth + 0.008), (0,depth + 0.008), (0,0)]
    tool = [(0,-0.005), (mouth + 0.005 * slope,-0.005),
            (hole,depth), (hole,height + 0.01), (0,height + 0.01), (0,-0.005)]
    return (f" | union(revolve({boss}, segs=64) | move({center},0,0))"
            f" | cut(revolve({tool}, segs=64) | move({center},0,0))")


def bearing_roller(dimensions, size, length, standard, *, corner_radius=None):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    check_length(row, size, length, "mm")
    radius = result["diameter_mm"] / 2
    if standard == NEEDLE_ROLLER_STANDARD:
        return rounded_needle(result, radius, length)
    if standard == TAPERED_ROLLER_SERIES:
        angle = positive_number(row["included_angle_deg"], "Included taper angle (deg)")
        if angle >= 180:
            raise ValueError("The included angle must be less than 180 degrees")
        small_radius = positive_mm(radius - length * math.tan(math.radians(angle / 2)), "Small-end radius")
        profile = [(small_radius, 0), (radius, length)]
        result.update(length_mm=length, included_angle_deg=angle, small_end_diameter_mm=2 * small_radius,
                      datum="Small end Z = 0 mm, larger end along +Z",
                      representation="Tapered roller fit envelope with flat end faces and nominal cone")
        return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result
    corner = positive_mm(row["corner_mm"] if corner_radius is None else corner_radius, "End corner radius")
    corner_limits = row.get("corner_limits_mm", {}).get(f"{length:g}")
    if corner_limits is not None:
        lower, upper = corner_limits
        if not lower <= corner <= upper:
            raise ValueError(f"{size} × {length:g} permits a circular end corner from {lower:g} to {upper:g} mm")
        result.update(min_corner_radius_mm=lower, max_corner_radius_mm=upper)
    elif corner_radius is not None:
        raise ValueError("A custom corner radius requires verified limits for the selected diameter and length")
    if corner >= radius or 2 * corner >= length:
        raise ValueError("Both corners must fit within the roller envelope")
    profile = []
    for step in range(13):
        angle = math.pi * step / 24
        profile.append((radius - corner + corner * math.sin(angle), corner * (1 - math.cos(angle))))
    profile.extend((r, length - z) for r, z in reversed(profile[:]))
    result.update(length_mm=length, corner_mm=corner,
                  datum="First end face Z = 0 mm, roller axis along +Z",
                  representation="Cylindrical roller with circular edge breaks and nominal rolling surface")
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def rounded_needle(result, radius, length):
    if 2 * radius >= length:
        raise ValueError("The rounded ends must leave room for the cylindrical rolling surface")
    profile = crowned_pin_end(radius, radius, 0, 1)
    profile.extend(reversed(crowned_pin_end(radius, radius, length, -1)))
    result.update(length_mm=length, end_radius_mm=radius,
                  datum="First end pole Z = 0 mm, opposite end along +Z",
                  representation="Needle roller with nominal cylindrical rolling surface and hemispherical ends")
    return f'units("mm")\ncomponent = revolve({profile}, segs=96)\n', result


def e_clip(dimensions, size, standard, state):
    row, result = sourced_row(dimensions, standard, size)
    groove = positive_mm(row["groove_diameter_mm"], "Nominal groove diameter")
    groove_width = positive_mm(row["groove_width_mm"], "Minimum groove width")
    thickness = positive_mm(row["thickness_mm"], "Stock thickness")
    free_od = positive_mm(row["free_od_mm"], "Free outside diameter")
    free_gap = positive_mm(row["free_gap_mm"], "Free opening")
    seated_limit = positive_mm(row["seated_od_limit_mm"], "Installed clearance diameter")
    shaft_min = positive_mm(row["shaft_min_mm"], "Minimum shaft diameter")
    shaft_max = positive_mm(row["shaft_max_mm"], "Maximum shaft diameter")
    margin = positive_mm(row["edge_margin_mm"], "Minimum edge margin")
    if not (free_gap < groove < shaft_min <= shaft_max and thickness < groove_width
            and max(groove, math.sqrt(2) * free_gap) < free_od <= seated_limit):
        raise ValueError("The clip and shaft groove require consistent opening, diameters and stock thickness")

    groove_radius = groove / 2
    # Select a small free-state interference for the nominal locating circle.
    # Seated geometry is an assembly envelope with three nominal contacts.
    free_radius = groove_radius - (groove - free_gap) / 8
    locating = groove_radius if state == "seated" else free_radius
    radius = min(seated_limit / 2, free_od / 2 + locating - free_radius)
    open_angle = math.asin(free_gap / (2 * free_radius))
    prong = (locating * math.cos(open_angle), locating * math.sin(open_angle))
    outer_angle = math.pi / 4
    shoulder = radius * math.cos(outer_angle)
    lip_controls = [prong, ((prong[0] + shoulder) / 2, prong[1]),
                    (1.2 * shoulder, 0.8 * shoulder), (shoulder, shoulder)]
    lip = []
    for index in range(13):
        t = index / 12
        weights = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
        lip.append(tuple(sum(weight * point[axis] for point, weight in zip(lip_controls, weights))
                         for axis in (0, 1)))

    outer = [(radius * math.cos(math.radians(degrees)), radius * math.sin(math.radians(degrees)))
             for degrees in range(48, 315, 3)]
    pocket_depth = (radius - locating) * 0.62
    inner = []
    for index in range(1, 61):
        fraction = index / 60
        angle = open_angle + (math.pi - open_angle) * fraction
        # A shorter return to the rear contact forms the middle prong.
        relief = min(fraction / 0.42, (1 - fraction) / 0.24, 1)
        contact_radius = locating + pocket_depth * relief ** 2 * (3 - 2 * relief)
        inner.append((contact_radius * math.cos(angle), contact_radius * math.sin(angle)))
    profile = lip + outer + [(x, -y) for x, y in reversed(lip)]
    profile += [(x, -y) for x, y in inner[:-1]] + list(reversed(inner))
    result.update(state=state, groove_diameter_mm=groove, groove_width_mm=groove_width,
                  thickness_mm=thickness, opening_mm=2 * prong[1], free_opening_mm=free_gap,
                  outside_diameter_mm=2 * radius, installed_clearance_diameter_mm=seated_limit,
                  shaft_diameter_range_mm=[shaft_min, shaft_max], groove_edge_margin_mm=margin,
                  prong_locating_diameter_mm=2 * locating,
                  datum="Groove axis X = Y = 0 mm, opening along +X, lower face Z = 0 mm",
                  representation=f"Three-prong E-clip with an idealized {state}-state assembly outline")
    return f'units("mm")\ncomponent = extrude2d({profile}, 0, {thickness})\n', result


def wire_snap_ring(dimensions, size, standard, state):
    row, result = sourced_row(dimensions, standard, size)
    groove = positive_mm(row["groove_diameter_mm"], "Groove diameter")
    groove_radius = positive_mm(row["groove_radius_mm"], "Groove section radius")
    gap = positive_mm(row["free_gap_mm"], "Approximate free end gap")
    wire = positive_mm(row["wire_diameter_mm"], "Wire diameter")
    section_radius = wire / 2
    internal = standard == BORE_WIRE_RING_STANDARD
    if internal:
        housing = positive_mm(row["housing_bore_mm"], "Housing bore")
        free_diameter = positive_mm(row["free_od_mm"], "Free outside diameter")
        if not 2 * wire < groove < free_diameter or not groove - 2 * wire < housing < groove:
            raise ValueError("The wire needs clearance in the groove and must project into the housing bore")
        result.update(housing_bore_mm=housing, free_od_mm=free_diameter)
        side, axis, offset = "Internal", "Housing", -section_radius
    else:
        shaft = positive_mm(row["shaft_diameter_mm"], "Shaft diameter")
        free_diameter = positive_mm(row["free_bore_mm"], "Free inside diameter")
        if not free_diameter < groove < shaft < groove + 2 * wire:
            raise ValueError("The wire needs clearance in the groove and must project beyond the shaft")
        result.update(shaft_diameter_mm=shaft, free_bore_mm=free_diameter)
        side, axis, offset = "External", "Shaft", section_radius
    if gap >= free_diameter or groove_radius < section_radius:
        raise ValueError("The snap ring needs a valid free opening and groove radius")

    free_rail = free_diameter / 2 + offset
    free_angle = math.tau - 2 * math.asin(gap / free_diameter)
    rail = groove / 2 + offset if state == "seated" else free_rail
    sweep = free_angle * free_rail / rail
    if sweep >= math.tau:
        raise ValueError("The wire ends would touch or overlap in the nominal groove")
    half_opening = (math.tau - sweep) / 2
    station_angles = [half_opening + sweep * index / 192 for index in range(193)]
    path = [(rail * math.cos(angle), rail * math.sin(angle), section_radius) for angle in station_angles]
    section = [(section_radius * math.cos(math.tau * index / 24),
                section_radius * math.sin(math.tau * index / 24)) for index in range(24)]
    result.update(state=state, groove_diameter_mm=groove, groove_radius_mm=groove_radius, free_gap_mm=gap,
                  wire_diameter_mm=wire, bore_mm=2 * rail - wire, outside_diameter_mm=2 * rail + wire,
                  centreline_length_mm=free_rail * free_angle,
                  datum=f"{axis} axis X = Y = 0 mm, opening along +X, lower wire tangent Z = 0 mm",
                  representation=f"{side} round-wire snap ring with flat cut ends in the {state} state")
    return f'units("mm")\ncomponent = sweep({section}, {path})\n', result


def timber_ring_connector(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    if row.get("type") in ("A2", "A3"):
        return split_timber_ring(row, result)
    if row.get("type") == "A4":
        return cast_timber_ring(row, result)
    if row.get("type") == "A5":
        return rectangular_timber_ring(row, result)
    diameter = positive_mm(row["outside_diameter_mm"], "Outside diameter")
    nominal_height = positive_mm(row["height_mm"], "Nominal connector height")
    nominal_thickness = positive_mm(row["thickness_mm"], "Nominal wall thickness")
    nominal_radius = positive_mm(row["section_radius_mm"], "Nominal section radius")
    height = positive_mm(row.get("cad_height_mm", nominal_height), "Modeled height")
    thickness = positive_mm(row.get("cad_thickness_mm", nominal_thickness), "Modeled wall thickness")
    radius = positive_mm(row.get("cad_section_radius_mm", nominal_radius), "Modeled section radius")
    if max(abs(height - nominal_height), abs(thickness - nominal_thickness),
           abs(radius - nominal_radius)) > 0.5:
        raise ValueError("Selected Type A1 dimensions must be within 0.5 mm of the nominal dimensions")
    profile, land_width = rounded_timber_ring_profile(diameter, height, thickness, radius)
    result.update(type="A1", outside_diameter_mm=diameter, nominal_height_mm=nominal_height,
                  nominal_thickness_mm=nominal_thickness, nominal_section_radius_mm=nominal_radius,
                  height_mm=height, thickness_mm=thickness, section_radius_mm=radius,
                  end_land_width_mm=land_width, material="EN AC-AlSi9Cu3(Fe)",
                  datum="Connector axis X = Y = 0 mm, lower face Z = 0 mm, largest diameter at mid-height",
                  representation="Closed Type A1 timber ring connector with a rounded section and flat end lands")
    return f'units("mm")\ncomponent = revolve({profile}, segs=128)\n', result


def timber_block_connector(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    if row["type"] != "D1":
        raise ValueError("This timber block generator supports EN 912 Type D1")
    outer = positive_mm(row["outside_diameter_mm"], "Midplane diameter") / 2
    end = positive_mm(row["end_diameter_mm"], "End face diameter") / 2
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    height = positive_mm(row["height_mm"], "Connector height")
    segments = 128
    bore_corner = bore / math.cos(math.pi / segments)
    if not bore_corner < end < outer:
        raise ValueError("The bore and bevel must leave material on both end faces")
    profile = [(bore_corner, 0), (end, 0), (outer, height / 2),
               (end, height), (bore_corner, height), (bore_corner, 0)]
    result.update(type="D1", outside_diameter_mm=2 * outer, end_diameter_mm=2 * end,
                  bolt_hole_diameter_mm=2 * bore, height_mm=height,
                  bevel_angle_to_axis_deg=math.degrees(math.atan2(outer - end, height / 2)),
                  material="Clear oak (Quercus spp.)", grain_direction=[1, 0, 0],
                  datum="Bolt axis X = Y = 0 mm, lower face Z = 0 mm, nominal grain direction X",
                  representation="Type D1 double-sided bevelled oak timber connector with an axial bore")
    return f'units("mm")\ncomponent = revolve({profile}, segs={segments})\n', result


def timber_shear_plate(dimensions, size, standard):
    row, result = sourced_row(dimensions, standard, size)
    if row["type"] == "B1":
        return cast_timber_shear_plate(row, result)
    if row["type"] == "B3":
        return slotted_timber_shear_plate(row, result)
    if row["type"] == "B4":
        return flanged_timber_shear_plate(row, result)
    if row["type"] != "B2":
        raise ValueError("This shear plate generator supports EN 912 Types B1 through B4")
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    height = positive_mm(row["height_mm"], "Plate height")
    web = positive_mm(row["web_thickness_mm"], "Web thickness")
    wall = positive_mm(row["flange_thickness_mm"], "Flange thickness")
    bend = positive_mm(row["cad_inside_bend_radius_mm"], "Selected inside bend radius")
    nail = positive_mm(row["cad_nail_hole_diameter_mm"], "Selected nail hole diameter") / 2
    pitch = positive_mm(row["cad_nail_hole_spacing_mm"], "Selected nail hole spacing") / 2
    if web != wall:
        raise ValueError("The pressed B2 section requires equal web and flange thickness")
    bend_axis_r = outer - wall - bend
    bend_axis_z = web + bend
    if not bore + nail < pitch < bend_axis_r - nail or height <= bend_axis_z:
        raise ValueError("The flange bend and nail holes must fit within the plate")

    angles = [math.pi * index / 32 for index in range(-16, 1)]
    outer_bend = [(bend_axis_r + (bend + wall) * math.cos(angle),
                   bend_axis_z + (bend + wall) * math.sin(angle)) for angle in angles]
    inner_bend = [(bend_axis_r + bend * math.cos(angle),
                   bend_axis_z + bend * math.sin(angle)) for angle in reversed(angles)]
    profile = ([(bore, 0)] + outer_bend + [(outer, height), (outer - wall, height)]
               + inner_bend + [(bore, web), (bore, 0)])
    cuts = "".join(f" | cut(cyl({nail}, {web + 2}, segs=48, z0=-1) | move({x},0,0))"
                   for x in (-pitch, pitch))
    result.update(type="B2", outside_diameter_mm=2 * outer, bolt_hole_diameter_mm=2 * bore,
                  height_mm=height, web_thickness_mm=web, flange_thickness_mm=wall,
                  cad_inside_bend_radius_mm=bend, cad_nail_hole_diameter_mm=2 * nail,
                  cad_nail_hole_spacing_mm=2 * pitch, material="Hot-rolled steel",
                  datum="Bolt axis X = Y = 0 mm, flat underside Z = 0 mm, nail holes on X",
                  representation="Type B2 pressed timber shear plate with a curved flange and two nail holes")
    return f'units("mm")\ncomponent = revolve({profile}, segs=128){cuts}\n', result


def cast_timber_shear_plate(row, result):
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    tip = positive_mm(row["flange_tip_diameter_mm"], "Flange tip diameter") / 2
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    hub = positive_mm(row["hub_diameter_mm"], "Hub diameter") / 2
    min_web = positive_mm(row["min_web_thickness_mm"], "Minimum plate thickness")
    thickness = positive_mm(row["max_thickness_mm"], "Maximum plate and flange thickness")
    height = positive_mm(row["height_mm"], "Overall height")
    hub_height = positive_mm(row["hub_height_mm"], "Hub height above plate")
    nominal_radius = positive_mm(row["approx_flange_radius_mm"], "Approximate flange radius")
    screw = positive_mm(row["screw_hole_diameter_mm"], "Screw hole diameter") / 2
    pitch = positive_mm(row["screw_hole_spacing_mm"], "Screw hole spacing") / 2
    sink = positive_mm(row["countersink_depth_mm"], "Countersink depth")
    shoulder = height - hub_height
    flange_root = outer - thickness
    mouth = screw + sink
    if not (bore < hub < pitch - mouth < pitch + mouth < flange_root < tip < outer
            and sink < min_web <= thickness < shoulder):
        raise ValueError("The hub, countersunk holes and tapered flange must fit within the plate")

    setback = outer - tip
    chord = math.hypot(setback, shoulder)
    # Keep the maximum diameter at the shoulder even if the approximate radius is too small.
    radius = max(nominal_radius, chord ** 2 / (2 * setback))
    center_z = shoulder / 2 + setback / chord * math.sqrt(radius ** 2 - chord ** 2 / 4)
    center_r = outer - math.sqrt(radius ** 2 - (shoulder - center_z) ** 2)
    outside = [(center_r + math.sqrt(radius ** 2 - (z - center_z) ** 2), z)
               for z in (shoulder * step / 20 for step in range(19, -1, -1))]
    root_z = shoulder - min_web
    inside = [(flange_root + (tip - flange_root) * (1 - fraction) ** 2, root_z * fraction)
              for fraction in (step / 16 for step in range(1, 17))]
    web = [(bore + (flange_root - bore) * fraction,
            shoulder - thickness + (thickness - min_web) * fraction ** 2)
           for fraction in (step / 20 for step in range(19, -1, -1))]
    profile = ([(bore, height), (hub, height), (hub, shoulder), (outer, shoulder)]
               + outside + inside + web + [(bore, height)])

    tool = [(0, -1), (screw, -1), (screw, shoulder - sink),
            (mouth + 1, shoulder + 1), (0, shoulder + 1), (0, -1)]
    cuts = "".join(f" | cut(revolve({tool}, segs=64) | move({x},0,0))" for x in (-pitch, pitch))
    result.update(type="B1", outside_diameter_mm=2 * outer, flange_tip_diameter_mm=2 * tip,
                  bolt_hole_diameter_mm=2 * bore, hub_diameter_mm=2 * hub,
                  min_web_thickness_mm=min_web, max_thickness_mm=thickness,
                  height_mm=height, hub_height_mm=hub_height, embedment_mm=shoulder,
                  approx_flange_radius_mm=nominal_radius, cad_outside_flange_radius_mm=radius,
                  screw_hole_diameter_mm=2 * screw, screw_hole_spacing_mm=2 * pitch,
                  countersink_depth_mm=sink, countersink_angle_deg=90,
                  material="EN AC-AlSi9Cu3(Fe)",
                  datum="Bolt axis X = Y = 0 mm, flange tip Z = 0 mm, screw holes on X",
                  representation="Type B1 cast aluminium timber shear plate with opposite hub and tapered flange")
    return f'units("mm")\ncomponent = revolve({profile}, segs=128){cuts}\n', result


def slotted_timber_shear_plate(row, result):
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    height = positive_mm(row["height_mm"], "Overall height")
    web = positive_mm(row["web_thickness_mm"], "Web thickness")
    flange = positive_mm(row["flange_thickness_mm"], "Flange thickness")
    hub = positive_mm(row["cad_hub_diameter_mm"], "Selected hub diameter") / 2
    hub_height = positive_mm(row["cad_hub_height_mm"], "Selected overall hub height")
    clearance = positive_mm(row["cad_aperture_rim_land_mm"], "Selected web land at flange")
    pocket_radius = positive_mm(row["cad_aperture_diameter_mm"], "Selected aperture diameter") / 2
    pocket_x = positive_mm(row["cad_aperture_center_x_mm"], "Selected aperture center X")
    pocket_y = positive_mm(row["cad_aperture_center_y_mm"], "Selected aperture center Y")
    slot_half_width = positive_mm(row["cad_slot_width_mm"], "Selected slot width") / 2
    slot_shoulder = positive_mm(row["cad_slot_shoulder_radius_mm"], "Selected slot shoulder radius")
    nail = positive_mm(row["cad_slot_end_diameter_mm"], "Selected nail slot end diameter") / 2
    nail_center = positive_mm(row["cad_slot_end_center_mm"], "Selected nail slot end center")
    cut_limit = outer - flange - clearance
    pocket_center = math.hypot(pocket_x, pocket_y)
    if not (bore < hub < min(pocket_center - pocket_radius, nail_center - nail)
            and web < hub_height < height and pocket_radius < pocket_x
            and pocket_y - pocket_radius > slot_half_width > 2 * nail
            and pocket_center - pocket_radius < cut_limit < pocket_center + pocket_radius
            and nail_center < slot_shoulder < cut_limit):
        raise ValueError("Hub, flange and web cutouts must fit without overlapping")
    if math.hypot(slot_shoulder, slot_half_width) >= cut_limit:
        raise ValueError("The slot shoulder must fit inside the rim")

    intersection_x = (cut_limit ** 2 + pocket_center ** 2 - pocket_radius ** 2) / (2 * pocket_center)
    rim_angle = math.acos(intersection_x / cut_limit)
    pocket_angle = math.acos((intersection_x - pocket_center) / pocket_radius)
    lens = [(cut_limit * math.cos(angle), cut_limit * math.sin(angle))
            for angle in (-rim_angle + 2 * rim_angle * step / 16 for step in range(17))]
    lens += [(pocket_center + pocket_radius * math.cos(angle), pocket_radius * math.sin(angle))
             for angle in (pocket_angle + (math.tau - 2 * pocket_angle) * step / 32
                           for step in range(1, 32))]
    slot_angle = math.asin(slot_half_width / cut_limit)
    slot = [(cut_limit * math.cos(angle), cut_limit * math.sin(angle))
            for angle in (-slot_angle + 2 * slot_angle * step / 16 for step in range(17))]
    slot += [(slot_shoulder, slot_half_width - nail), (slot_shoulder, nail)]
    slot += [(nail_center + nail * math.cos(angle), nail * math.sin(angle))
             for angle in (math.pi / 2 + math.pi * step / 16 for step in range(17))]
    slot += [(slot_shoulder, -nail), (slot_shoulder, -slot_half_width + nail)]

    profile = [(bore, 0), (outer, 0), (outer, height), (outer - flange, height),
               (outer - flange, web), (hub, web), (hub, hub_height), (bore, hub_height), (bore, 0)]
    cuts = [(lens, math.degrees(math.atan2(y, x)))
            for x in (-pocket_x, pocket_x) for y in (-pocket_y, pocket_y)]
    cuts.extend(((slot, 0), (slot, 180)))
    tools = "".join(f" | cut(extrude2d({polygon}, -1, {web + 1}) | rot(0,0,{angle}))"
                    for polygon, angle in cuts)
    result.update({key: value for key, value in row.items() if key.startswith("cad_")})
    result.update(type="B3", outside_diameter_mm=2 * outer, bolt_hole_diameter_mm=2 * bore,
                  height_mm=height, web_thickness_mm=web, flange_thickness_mm=flange,
                  material="Malleable cast iron to EN 1562",
                  datum="Bolt axis X = Y = 0 mm, flat underside Z = 0 mm, nail slots on X",
                  representation="Type B3 cast timber shear plate with a same-face hub and flange, four apertures and two nail slots")
    return f'units("mm")\ncomponent = revolve({profile}, segs=128){tools}\n', result


def flanged_timber_shear_plate(row, result):
    diameter = positive_mm(row["outside_diameter_mm"], "Outside diameter")
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    height = positive_mm(row["height_mm"], "Overall height")
    thickness = positive_mm(row["thickness_mm"], "Plate and nominal flange thickness")
    radius = positive_mm(row["cad_flange_face_radius_mm"], "Selected flange face radius")
    outer = diameter / 2
    web_underside = height - thickness
    widest_z = height - thickness / 2
    if not (bore < outer - thickness and thickness < height and widest_z < radius):
        raise ValueError("The bore, web and curved flange must fit within the plate")

    def setback(z):
        dz = z - widest_z
        return dz ** 2 / (radius + math.sqrt(radius ** 2 - dz ** 2))

    tip_land = thickness - 2 * setback(0)
    if tip_land <= 0:
        raise ValueError("The flange faces must leave material at the tip")
    outside_z = [widest_z * step / 24 for step in range(25)]
    outside_z += [widest_z + (height - widest_z) * step / 8 for step in range(1, 9)]
    inside_z = [web_underside * step / 24 for step in range(24, -1, -1)]
    profile = ([(outer - setback(z), z) for z in outside_z]
               + [(bore, height), (bore, web_underside)]
               + [(outer - thickness + setback(z), z) for z in inside_z])
    profile.append(profile[0])
    result.update(type="B4", outside_diameter_mm=diameter, bolt_hole_diameter_mm=2 * bore,
                  height_mm=height, thickness_mm=thickness, cad_flange_face_radius_mm=radius,
                  cad_tip_land_width_mm=tip_land, material="EN-GJL-150 or EN-GJL-200",
                  datum="Bolt axis X = Y = 0 mm, flange tip Z = 0 mm, widest diameter at web midplane",
                  representation="Type B4 grey cast iron timber shear plate with a curved peripheral flange")
    return f'units("mm")\ncomponent = revolve({profile}, segs=128)\n', result


def timber_toothed_plate(dimensions, size, standard, nail_holes=False, tooth_layout=None, spike_alignment=None):
    row, result = sourced_row(dimensions, standard, size)
    if spike_alignment is not None and row["type"] != "C10":
        raise ValueError("Spike alignment selection is available for EN 912 Type C10")
    if row["type"] == "C8":
        return square_bored_timber_plate(row, result, nail_holes, tooth_layout)
    if tooth_layout is not None:
        raise ValueError("Tooth layout selection is available for EN 912 Type C8")
    if row["type"] in ("C10", "C11"):
        if nail_holes:
            raise ValueError("Optional nail holes are unavailable for this cast spiked plate")
        return cast_spiked_timber_plate(row, result, spike_alignment)
    if row["type"] == "C9":
        return square_bored_timber_plate(row, result, nail_holes, None)
    if row["type"] == "C2":
        return single_sided_timber_plate(row, result)
    if row["type"] == "C7":
        return single_sided_timber_plate(row, result, nail_holes)
    if row["type"] in ("C3", "C4"):
        return oblong_timber_plate(row, result)
    if row["type"] == "C5":
        return square_timber_plate(row, result)
    plate_type = row["type"]
    if plate_type not in ("C1", "C6"):
        raise ValueError("This toothed plate generator supports EN 912 Types C1 through C11")
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    height = positive_mm(row["height_mm"], "Overall height")
    stock = positive_mm(row["thickness_mm"], "Sheet thickness")
    outer_teeth = 24 if plate_type == "C6" else row["outer_teeth"]
    inner_teeth = 0 if plate_type == "C6" else row["inner_teeth"]
    inner_height = None if plate_type == "C6" else row["inner_tooth_height_mm"]
    root = positive_mm(row["cad_outer_root_diameter_mm"], "Selected outside root diameter") / 2
    base_fraction = positive_number(row["cad_tooth_base_fraction"], "Selected tooth base fraction")
    if not (isinstance(outer_teeth, int) and outer_teeth >= 4 and outer_teeth % 2 == 0
            and isinstance(inner_teeth, int) and inner_teeth >= 0 and inner_teeth % 2 == 0):
        raise ValueError("Tooth counts must be even integers")
    if bool(inner_teeth) != bool(inner_height):
        raise ValueError("Inner tooth count and projection must be supplied together")
    if inner_height is not None:
        inner_height = positive_mm(inner_height, "Inner tooth height")
    outer_height = (height - stock) / 2
    bore_vertices = inner_teeth or 96
    bore_corner = bore / math.cos(math.pi / bore_vertices)
    if not (bore_corner + 2 * stock < root < outer and 0 < base_fraction < 1 and outer_height > 0
            and (inner_height is None or inner_height <= outer_height)):
        raise ValueError("The bore, web and tooth profiles must fit within the plate dimensions")

    outer_angles = (math.tau * index / outer_teeth for index in range(outer_teeth))
    outside = [((outer if index % 2 == 0 else root) * math.cos(angle),
                (outer if index % 2 == 0 else root) * math.sin(angle))
               for index, angle in enumerate(outer_angles)]
    inside = [(bore_corner * math.cos(angle), bore_corner * math.sin(angle))
              for angle in (math.tau * i / bore_vertices for i in range(bore_vertices))]
    plate = (f"extrude2d({outside}, {-stock / 2}, {stock / 2})"
             f" | cut(extrude2d({inside}, {-stock}, {stock}))")
    additions = timber_plate_teeth(outside, outer_height, stock, base_fraction)
    if inner_teeth:
        additions += timber_plate_teeth(list(reversed(inside)), inner_height, stock, base_fraction)
    holes = ""
    nail_diameter = nail_spacing = None
    if nail_holes:
        nail_diameter = positive_mm(row["cad_nail_diameter_mm"], "Selected nail hole diameter")
        nail_spacing = positive_mm(row["cad_nail_spacing_mm"], "Selected nail hole spacing")
        nail_radius = nail_diameter / 2
        location = nail_spacing / 2
        if not bore_corner + stock < location - nail_radius < location + nail_radius < root - stock:
            raise ValueError("Nail holes must fit between the tooth rows")
        holes = "".join(f" | cut(cyl({nail_radius}, {2 * stock}, segs=32, z0={-stock}) | move({x},0,0))"
                        for x in (-location, location))
    result.update(type=plate_type, outside_diameter_mm=2 * outer, bolt_hole_diameter_mm=2 * bore,
                  height_mm=height, thickness_mm=stock, outer_teeth=outer_teeth, inner_teeth=inner_teeth,
                  outer_tooth_height_mm=outer_height, inner_tooth_height_mm=inner_height,
                  cad_outer_root_diameter_mm=2 * root, cad_tooth_base_fraction=base_fraction,
                  nail_holes=nail_holes, cad_nail_diameter_mm=nail_diameter, cad_nail_spacing_mm=nail_spacing,
                  datum="Bolt axis X = Y = 0 mm, sheet midplane Z = 0 mm, optional nail holes on X",
                  representation=f"Type {plate_type} stamped timber plate with alternating triangular teeth on both sides")
    if plate_type == "C6":
        result["material"] = "Hot-dip galvanized cold-formed low-carbon steel"
    return f'units("mm")\ncomponent = {plate}{additions}{holes}\n', result


def single_sided_timber_plate(row, result, nail_holes=True):
    plate_type = row["type"]
    outer = positive_mm(row["outside_diameter_mm"], "Outside diameter") / 2
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    height = positive_mm(row["height_mm"], "Overall height")
    stock = positive_mm(row["thickness_mm"], "Sheet thickness")
    collar = positive_mm(row["collar_height_mm"], "Collar height above underside")
    root = positive_mm(row["cad_outer_root_diameter_mm"], "Selected outside root diameter") / 2
    base_fraction = positive_number(row["cad_tooth_base_fraction"], "Selected tooth base fraction")
    outer_teeth = 12 if plate_type == "C7" else row["outer_teeth"]
    inner_teeth = 0 if plate_type == "C7" else row["inner_teeth"]
    if not (isinstance(outer_teeth, int) and outer_teeth >= 4
            and isinstance(inner_teeth, int) and inner_teeth >= 0):
        raise ValueError("Tooth counts must be nonnegative integers with at least four exterior teeth")
    segments = 128
    bore_corner = bore / math.cos(math.pi / segments)
    if not (stock < collar < height and bore_corner + stock < root < outer and 0 < base_fraction < 1):
        raise ValueError("The bore, collar and tooth profiles must fit within the plate")

    projection = height - stock
    outer_angles = (math.pi * index / outer_teeth for index in range(2 * outer_teeth))
    outside = [((outer if index % 2 == 0 else root) * math.cos(angle),
                (outer if index % 2 == 0 else root) * math.sin(angle))
               for index, angle in enumerate(outer_angles)]
    plate = (f"extrude2d({outside}, {-stock / 2}, {stock / 2})"
             f" | union(cyl({bore_corner + stock}, {collar - stock / 4}, segs={segments}, z0={-stock / 4}))"
             f" | cut(cyl({bore_corner}, {collar + 2 * stock}, segs={segments}, z0={-stock}))")
    perimeter_teeth = timber_plate_teeth(outside, projection, stock, base_fraction, single_sided=True)
    tooth_circle = None
    punches, raised_teeth = [], []
    if inner_teeth:
        tooth_circle = positive_mm(row["inner_tooth_circle_mm"], "Inner tooth circle diameter")
        bend_radius = tooth_circle / 2
        half_base = positive_mm(row["cad_inner_tooth_base_mm"], "Selected inner tooth base width") / 2
        if (bend_radius - stock <= bore + stock
                or math.hypot(bend_radius, half_base) >= root
                or bend_radius + projection >= root):
            raise ValueError("The inner teeth and their punch openings must fit between the collar and outer edge")
        punch = [(bend_radius, -half_base), (bend_radius + projection, 0), (bend_radius, half_base)]
        for index in range(inner_teeth):
            angle = 90 + index * 360 / inner_teeth
            theta = math.radians(angle)
            punches.append(f" | cut(extrude2d({punch}, {-stock}, {stock}) | rot(0,0,{angle}))")
            raised_teeth.append(timber_plate_tooth(bend_radius * math.cos(theta), bend_radius * math.sin(theta),
                                                  angle + 90, half_base, projection, stock, 1))
    holes = ""
    nail_diameter = nail_spacing = None
    if nail_holes:
        nail_diameter = positive_mm(row["cad_nail_diameter_mm"], "Selected nail hole diameter")
        nail_spacing = positive_mm(row["cad_nail_spacing_mm"], "Selected nail hole spacing")
        nail = nail_diameter / 2
        pitch = nail_spacing / 2
        if not bore_corner + stock < pitch - nail < pitch + nail < root - stock:
            raise ValueError("Nail holes must fit between the collar and outer teeth")
        holes = "".join(f" | cut(cyl({nail}, {2 * stock}, segs=32, z0={-stock}) | move({x},0,0))"
                        for x in (-pitch, pitch))
    result.update(type=plate_type, outside_diameter_mm=2 * outer, bolt_hole_diameter_mm=2 * bore,
                  height_mm=height, thickness_mm=stock, collar_height_mm=collar,
                  outer_teeth=outer_teeth, inner_teeth=inner_teeth, inner_tooth_circle_mm=tooth_circle,
                  tooth_projection_mm=projection, cad_outer_root_diameter_mm=2 * root,
                  cad_tooth_base_fraction=base_fraction, cad_inner_tooth_base_mm=2 * half_base if inner_teeth else None,
                  nail_holes=nail_holes, cad_nail_diameter_mm=nail_diameter, cad_nail_spacing_mm=nail_spacing,
                  datum="Bolt axis X = Y = 0 mm, underside Z = 0 mm, nail holes on X",
                  representation=f"Type {plate_type} single-sided toothed timber plate with a raised bolt-hole collar")
    if plate_type == "C7":
        result.update(datum="Bolt axis X = Y = 0 mm, underside Z = 0 mm, optional nail holes on X",
                      material="Hot-dip galvanized cold-formed low-carbon steel")
    body = plate + "".join(punches) + perimeter_teeth + "".join(raised_teeth) + holes
    return f'units("mm")\ncomponent = {body} | move(0,0,{stock / 2})\n', result


def oblong_timber_plate(row, result):
    single_sided = row["type"] == "C4"
    length = positive_mm(row["length_mm"], "Plate length")
    width = positive_mm(row["width_mm"], "Plate width")
    stock = positive_mm(row["thickness_mm"], "Sheet thickness")
    high = positive_mm(row["high_tooth_mm"], "Tall tooth projection")
    low = positive_mm(row["low_tooth_mm"], "Short tooth projection")
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Centre hole diameter") / 2
    side_hole = positive_mm(row["side_hole_diameter_mm"], "Side hole diameter") / 2
    offset = positive_mm(row["cad_side_hole_offset_mm"], "Selected side hole offset")
    base_fraction = positive_number(row["cad_tooth_base_fraction"], "Selected tooth base fraction")
    if not (width < length and low < high and 0 < base_fraction < 1 and bore + side_hole < offset < length / 2):
        raise ValueError("The holes and tooth heights must fit within the oblong plate")

    outline = oblong_plate_outline(length, width, single_sided)
    centers = ((0, bore), (-offset, side_hole), (offset, side_hole))
    teeth = []
    for index, (x, y) in enumerate(outline):
        next_x, next_y = outline[(index + 1) % len(outline)]
        dx, dy = next_x - x, next_y - y
        edge = math.hypot(dx, dy)
        for hole_x, radius in centers:
            along = max(0, min(1, ((hole_x - x) * dx - y * dy) / edge ** 2))
            if math.hypot(x + along * dx - hole_x, y + along * dy) <= radius + stock:
                raise ValueError("A hole intersects the edge or tooth root")
        if single_sided:
            if index % 3:
                continue
            projection = low if 2 <= index // 3 % 7 <= 4 else high
        else:
            projection = low if 4 <= index % 14 < 10 else high
        side = 1 if single_sided or index % 2 == 0 else -1
        teeth.append(timber_plate_tooth((x + next_x) / 2, (y + next_y) / 2,
                                        math.degrees(math.atan2(dy, dx)), edge * base_fraction / 2,
                                        projection, stock, side))
    plate = f"extrude2d({outline}, {-stock / 2}, {stock / 2})"
    cutter_height = 2 * stock
    translation = ""
    if single_sided:
        collar = positive_mm(row["collar_height_mm"], "Collar height above underside")
        collar_outer = bore / math.cos(math.pi / 96) + stock
        if not (stock < collar < stock + high and collar_outer + side_hole < offset):
            raise ValueError("The centre collar must fit between the side holes and below the tooth tips")
        plate += (f" | union(cyl({collar_outer}, {collar - stock / 4}, "
                  f"segs=96, z0={-stock / 4}))")
        cutter_height += collar
        translation = f" | move(0,0,{stock / 2})"
        result["collar_height_mm"] = collar
    cutters = []
    for x, hole_radius in centers:
        corner = hole_radius / math.cos(math.pi / 96)
        cutters.append(f" | cut(cyl({corner}, {cutter_height}, segs=96, z0={-stock}) | move({x},0,0))")
    result.update(type=row["type"], length_mm=length, width_mm=width,
                  height_mm=stock + (high if single_sided else 2 * high),
                  thickness_mm=stock, high_tooth_mm=high, low_tooth_mm=low,
                  high_teeth=8 if single_sided else 16, low_teeth=6 if single_sided else 12, bolt_hole_diameter_mm=2 * bore,
                  side_hole_diameter_mm=2 * side_hole, cad_side_hole_offset_mm=offset,
                  cad_tooth_base_fraction=base_fraction, nail_holes=False,
                  datum="Centre hole at X = Y = 0 mm, long axis X, sheet midplane Z = 0 mm",
                  representation="Type C3 oblong timber plate with alternating tall and short tooth groups")
    if single_sided:
        result.update(datum="Centre hole at X = Y = 0 mm, long axis X, underside Z = 0 mm",
                      representation="Type C4 oblong timber plate with a raised collar and single-sided teeth")
    body = plate + "".join(cutters) + "".join(teeth) + translation
    return f'units("mm")\ncomponent = {body}\n', result


def oblong_plate_outline(length, width, single_sided):
    if single_sided:
        # C4 has a half-turn symmetry and a tooth on every third edge.
        stations = [(1, 0), (0.83, 0.25), (1, 0.4), (0.83, 0.70), (0.58, 0.60),
                    (0.66, 1), (0.44, 1), (0.29, 0.74), (0.29, 1), (0.15, 1),
                    (0, 0.74), (0, 1), (-0.15, 1), (-0.29, 0.74), (-0.29, 1),
                    (-0.44, 1), (-0.58, 0.60), (-0.68, 1), (-0.84, 0.70),
                    (-0.79, 0.22), (-1, 0.35)]
        upper = [(x * length / 2, y * width / 2) for x, y in stations]
        return upper + [(-x, -y) for x, y in upper]
    stations = [(1, 0), (0.76, 0.25), (0.79, 0.66), (0.55, 0.61),
                (0.41, 1), (0.275, 0.76), (0.14, 1), (0, 0.76)]
    quadrant = [(x * length / 2, y * width / 2) for x, y in stations]
    upper = quadrant + [(-x, y) for x, y in reversed(quadrant[:-1])]
    return upper + [(x, -y) for x, y in reversed(upper[1:-1])]


def square_timber_plate(row, result):
    side_length = positive_mm(row["side_length_mm"], "Plate side length")
    opening = positive_mm(row["opening_side_mm"], "Clear opening side length")
    stock = positive_mm(row["thickness_mm"], "Sheet thickness")
    height = positive_mm(row["height_mm"], "Overall height")
    nail = positive_mm(row["cad_nail_diameter_mm"], "Selected nail hole diameter") / 2
    corner_pitch = positive_mm(row["cad_nail_offset_mm"], "Selected corner hole offset")
    base_fraction = positive_number(row["cad_tooth_base_fraction"], "Selected tooth base fraction")
    half_side = side_length / 2
    half_opening = opening / 2
    outer_root = positive_mm(row["cad_outer_root_mm"], "Selected outside tooth root distance")
    inner_peak = positive_mm(row["cad_inner_peak_mm"], "Selected inner tooth peak distance")
    if not (half_opening < inner_peak < outer_root < half_side and
            inner_peak + nail + stock < corner_pitch and
            2 * corner_pitch + math.sqrt(2) * (nail + stock) < half_side + outer_root and
            height > stock and 0 < base_fraction < 1):
        raise ValueError("The opening and corner holes must fit between the tooth rows")
    outside = square_timber_outline(half_side, outer_root, outer_root, 8)
    inside = square_timber_outline(inner_peak, half_opening, half_opening, 4)
    projection = (height - stock) / 2
    plate = (f"extrude2d({outside}, {-stock / 2}, {stock / 2})"
             f" | cut(extrude2d({inside}, {-stock}, {stock}))")
    teeth = timber_plate_teeth(outside, projection, stock, base_fraction)
    teeth += timber_plate_teeth(list(reversed(inside)), projection, stock, base_fraction)
    holes = "".join(f" | cut(cyl({nail}, {2 * stock}, segs=32, z0={-stock}) | move({x},{y},0))"
                    for x in (-corner_pitch, corner_pitch) for y in (-corner_pitch, corner_pitch))
    result.update(type="C5", side_length_mm=side_length, opening_side_mm=opening, height_mm=height,
                  thickness_mm=stock, outer_teeth=len(outside), inner_teeth=len(inside),
                  tooth_projection_mm=projection, cad_outer_root_mm=outer_root,
                  cad_inner_peak_mm=inner_peak, cad_tooth_base_fraction=base_fraction,
                  nail_holes=True, cad_nail_diameter_mm=2 * nail, cad_nail_offset_mm=corner_pitch,
                  datum="Opening centred at X = Y = 0 mm, sides parallel to axes, sheet midplane Z = 0 mm",
                  representation="Type C5 square timber plate with alternating outer and inner teeth")
    return f'units("mm")\ncomponent = {plate}{teeth}{holes}\n', result


def square_bored_timber_plate(row, result, nail_holes, tooth_layout):
    single_sided = row["type"] == "C9"
    side_length = positive_mm(row["side_length_mm"], "Plate side length")
    bore = positive_mm(row["bolt_hole_diameter_mm"], "Bolt hole diameter") / 2
    stock = positive_mm(row["thickness_mm"], "Sheet thickness")
    height = positive_mm(row["height_mm"], "Overall height")
    inset = positive_mm(row["cad_fold_inset_mm"], "Selected depth of the inclined fold pattern")
    base_fraction = positive_number(row["cad_tooth_base_fraction"], "Selected tooth base fraction")
    corner = side_length / 2
    root = corner - inset
    run = inset / math.sqrt(3)
    layout = tooth_layout or "mixed"
    if layout not in ("mixed", "parallel"):
        raise ValueError("Choose the mixed or parallel Type C8 tooth layout")
    if not (bore + stock < root < corner and 3 * run < root and height > stock and 0 < base_fraction < 1):
        raise ValueError("The bore, web and tooth profiles must fit within the plate dimensions")
    if single_sided:
        # Four central fold lines on each edge. The two-part corner chamfer has no teeth.
        end = root - run
        right = [(corner, -end), (corner, -2 * run), (root, -run), (corner, 0),
                 (root, run), (corner, 2 * run), (corner, end), (root, root)]
    elif layout == "parallel":
        right = [(corner, corner * (index / 4 - 1)) for index in range(8)]
    else:
        right = [(root, -root), (corner, -root + run), (root, -root + 2 * run),
                 (root, -run), (corner, 0), (root, run),
                 (root, root - 2 * run), (corner, root - run)]
    outline = right + [(-y, x) for x, y in right] + [(-x, -y) for x, y in right] + [(y, -x) for x, y in right]
    segments = 128
    bore_corner = bore / math.cos(math.pi / segments)
    plate = f"extrude2d({outline}, {-stock / 2}, {stock / 2})"
    cutter_height = 2 * stock
    translation = ""
    fold_edges = None
    projection = (height - stock) / 2
    if single_sided:
        collar = positive_mm(row["collar_height_mm"], "Selected collar height above underside")
        if not stock < collar < height:
            raise ValueError("The collar must extend above the web and stay below the tooth tips")
        plate += (f" | union(cyl({bore_corner + stock}, {collar - stock / 4}, "
                  f"segs={segments}, z0={-stock / 4}))")
        cutter_height += collar
        translation = f" | move(0,0,{stock / 2})"
        projection = height - stock
        fold_edges = {index for index in range(len(outline)) if 1 <= index % len(right) <= 4}
    plate += f" | cut(cyl({bore_corner}, {cutter_height}, segs={segments}, z0={-stock}))"
    teeth = timber_plate_teeth(outline, projection, stock, base_fraction, single_sided, fold_edges)
    holes = ""
    nail_diameter = nail_spacing = None
    if nail_holes:
        nail_diameter = positive_mm(row["cad_nail_diameter_mm"], "Selected nail hole diameter")
        nail_spacing = positive_mm(row["cad_nail_spacing_mm"], "Selected nail hole spacing")
        nail = nail_diameter / 2
        pitch = nail_spacing / 2
        if not bore_corner + stock < pitch - nail < pitch + nail < root - stock:
            raise ValueError("Nail holes must fit between the bore and the perimeter teeth")
        holes = "".join(f" | cut(cyl({nail}, {2 * stock}, segs=32, z0={-stock}) | move({x},0,0))"
                        for x in (-pitch, pitch))
    result.update(type="C8", side_length_mm=side_length, height_mm=height, thickness_mm=stock,
                  bolt_hole_diameter_mm=2 * bore, outer_teeth=len(outline), tooth_projection_mm=projection,
                  tooth_layout=layout, cad_fold_inset_mm=inset if layout == "mixed" else None,
                  cad_tooth_base_fraction=base_fraction, nail_holes=nail_holes,
                  cad_nail_diameter_mm=nail_diameter, cad_nail_spacing_mm=nail_spacing,
                  datum="Bolt axis X = Y = 0 mm, sheet midplane Z = 0 mm, optional nail holes on X",
                  representation="Type C8 square double-sided toothed timber plate",
                  material="Hot-dip galvanized cold-formed low-carbon steel")
    if single_sided:
        result.update(type="C9", outer_teeth=len(fold_edges), tooth_layout=None, collar_height_mm=collar,
                      datum="Bolt axis X = Y = 0 mm, underside Z = 0 mm, optional nail holes on X",
                      representation="Type C9 square single-sided toothed timber plate with a raised collar")
    return f'units("mm")\ncomponent = {plate}{teeth}{holes}{translation}\n', result


def cast_spiked_timber_plate(row, result, spike_alignment):
    single_sided = row["type"] == "C11"
    outer = positive_mm(row["outside_diameter_mm"], "Ring outside diameter") / 2
    bore = positive_mm(row["inside_diameter_mm"], "Ring inside diameter") / 2
    height = positive_mm(row["height_mm"], "Overall height")
    stock = positive_mm(row["thickness_mm"], "Ring web thickness")
    root = positive_mm(row["spike_root_diameter_mm"], "Spike root diameter") / 2
    tip = positive_mm(row["cad_spike_tip_diameter_mm"], "Selected truncated tip diameter") / 2
    rings = [positive_mm(row["inner_spike_circle_mm"], "Inner spike circle diameter") / 2]
    if row["outer_spike_circle_mm"] is not None:
        rings.append(positive_mm(row["outer_spike_circle_mm"], "Outer spike circle diameter") / 2)
    count = row["spikes_per_face"]
    if not isinstance(count, int) or count < 4 or count % len(rings):
        raise ValueError("Spike count must divide equally into the spike circles")
    count_per_circle = count // len(rings)
    step = math.tau / count_per_circle
    alignment = None
    if not single_sided:
        alignment = spike_alignment or ("aligned" if row["faces_must_align"] else "staggered")
        if alignment not in ("aligned", "staggered") or (row["faces_must_align"] and alignment != "aligned"):
            raise ValueError("This size requires aligned spikes" if row["faces_must_align"] else "Invalid spike alignment")

    projection = height - stock if single_sided else (height - stock) / 2
    draft = math.tan(math.radians(7.5))
    cap_slope = math.tan(math.radians(60))
    cap_height = (root - projection * draft - tip) / (cap_slope - draft)
    if not (bore + root < rings[0] <= rings[-1] < outer - root and 0 < cap_height < projection):
        raise ValueError("The spike bases and tapered tips must fit the ring")
    if 2 * rings[0] * math.sin(step / 2) <= 2 * root:
        raise ValueError("Adjacent spike roots on the same circle overlap")
    if len(rings) == 2:
        spacing = math.hypot(rings[1] - rings[0], 2 * math.sqrt(math.prod(rings)) * math.sin(step / 4))
        if spacing <= 2 * root:
            raise ValueError("Spike roots on the inner and outer circles overlap")

    tip_start = projection - cap_height
    spike = [(0, -stock / 4), (root, -stock / 4), (root, 0), (root - tip_start * draft, tip_start),
             (tip, projection), (0, projection), (0, -stock / 4)]
    half_stock = stock / 2
    web = [(bore, -half_stock), (outer, -half_stock), (outer, half_stock), (bore, half_stock), (bore, -half_stock)]
    face_z = half_stock
    sides = (1, -1)
    if single_sided:
        web = cast_spiked_plate_collar(row, result, outer, bore, stock, projection, rings[0] - root)
        face_z = stock
        sides = (1,)
    additions = []
    for side in sides:
        for ring_index, radius in enumerate(rings):
            phase = step * (ring_index + (side < 0 and alignment == "staggered")) / 2
            for index in range(count_per_circle):
                angle = phase + step * index
                x, y = radius * math.cos(angle), radius * math.sin(angle)
                flip = "" if side > 0 else " | rot(180,0,0)"
                additions.append(f" | union(revolve({spike}, segs=32){flip} | move({x},{y},{side * face_z}))")
    result.update(type=row["type"], outside_diameter_mm=2 * outer, inside_diameter_mm=2 * bore,
                  height_mm=height, thickness_mm=stock, material="EN-GJMB-350-10 malleable cast iron",
                  spikes_per_face=count, spike_root_diameter_mm=2 * root, cad_spike_tip_diameter_mm=2 * tip,
                  spike_projection_mm=projection, spike_draft_deg=7.5, spike_tip_included_angle_deg=120,
                  inner_spike_circle_mm=2 * rings[0], outer_spike_circle_mm=row["outer_spike_circle_mm"],
                  spike_alignment=alignment, datum="Ring axis X = Y = 0 mm, web midplane Z = 0 mm",
                  representation="Type C10 malleable cast iron ring with conical spikes on both faces")
    if single_sided:
        result.update(datum="Bolt axis X = Y = 0 mm, flat underside Z = 0 mm",
                      representation="Type C11 malleable cast iron plate with a bore collar and conical spikes on one face")
    return f'units("mm")\ncomponent = revolve({web}, segs=128)' + "".join(additions) + "\n", result


def cast_spiked_plate_collar(row, result, outer, bore, stock, projection, radial_limit):
    rise = positive_mm(row["collar_rise_mm"], "Collar height above the web")
    top_radius = positive_mm(row["collar_diameter_mm"], "Collar diameter") / 2
    if not (bore <= top_radius < radial_limit and rise < projection):
        raise ValueError("The collar must fit around the bore and below the spikes")
    fillet, angle = None, None
    if row["collar_radius_mm"] is None:
        angle = positive_number(row["collar_transition_deg"], "Collar transition angle")
        if angle >= 90:
            raise ValueError("The collar transition must slope at an acute angle to the web")
        collar_root = top_radius + rise / math.tan(math.radians(angle))
        wall = [(top_radius, stock + rise)]
    else:
        fillet = positive_mm(row["collar_radius_mm"], "Collar radius")
        if rise > fillet or top_radius <= bore:
            raise ValueError("The rounded collar must leave a top land around the bore")
        sweep = math.acos(1 - rise / fillet)
        collar_root = top_radius + fillet * math.sin(sweep)
        angles = (sweep * step / 16 for step in range(16, 0, -1))
        wall = [(collar_root - fillet * math.sin(a), stock + fillet * (1 - math.cos(a))) for a in angles]
    if collar_root >= radial_limit:
        raise ValueError("The collar transition overlaps the spike roots")
    web = [(bore, 0), (outer, 0), (outer, stock), (collar_root, stock)] + list(reversed(wall))
    if top_radius > bore:
        web.append((bore, stock + rise))
    web.append(web[0])
    result.update(collar_diameter_mm=2 * top_radius, collar_rise_mm=rise, collar_radius_mm=fillet,
                  collar_transition_deg=angle)
    return web


def square_timber_outline(peak, root, run, zigzag_edges):
    # Each side includes its final tip. The edge to the next side forms the corner tooth.
    right = [(peak if index % 2 == 0 else root, -run + 2 * run * index / zigzag_edges)
             for index in range(zigzag_edges + 1)]
    return right + [(-y, x) for x, y in right] + [(-x, -y) for x, y in right] + [(y, -x) for x, y in right]


def timber_plate_teeth(perimeter, projection, stock, base_fraction, single_sided=False, fold_edges=None):
    teeth = []
    for index, (x, y) in enumerate(perimeter):
        if fold_edges is not None and index not in fold_edges:
            continue
        if fold_edges is None and single_sided and index % 2:
            continue
        next_x, next_y = perimeter[(index + 1) % len(perimeter)]
        dx, dy = next_x - x, next_y - y
        angle = math.degrees(math.atan2(dy, dx))
        half_base = math.hypot(dx, dy) * base_fraction / 2
        side = 1 if single_sided or index % 2 == 0 else -1
        teeth.append(timber_plate_tooth((x + next_x) / 2, (y + next_y) / 2,
                                        angle, half_base, projection, stock, side))
    return "".join(teeth)


def timber_plate_tooth(x, y, angle, half_base, projection, stock, side):
    face = side * stock / 2
    tip = face + side * projection
    section = [(-half_base, 0), (half_base, 0), (half_base, face), (0, tip), (-half_base, face)]
    # Keep the steel to the left of the oriented fold line.
    tooth = (f"extrude2d({section}, {-stock * 1.02}, {-stock * 0.02}) | rot(90,0,{angle})"
             f" | move({x},{y},0)")
    return f" | union({tooth})"


def rounded_timber_ring_profile(diameter, height, thickness, radius):
    if not height < 2 * radius or not 2 * thickness < diameter:
        raise ValueError("The rounded section must fit within the connector dimensions")
    outer = diameter / 2
    half_height = height / 2
    stations = [half_height * index / 16 for index in range(-16, 17)]
    setbacks = [z ** 2 / (radius + math.sqrt(radius ** 2 - z ** 2)) for z in stations]
    land_width = thickness - 2 * setbacks[-1]
    if land_width <= 0:
        raise ValueError("The section arcs must leave material at the end faces")
    profile = [(outer - setback, z + half_height) for z, setback in zip(stations, setbacks)]
    profile += [(outer - thickness + setback, z + half_height)
                for z, setback in reversed(list(zip(stations, setbacks)))]
    profile.append(profile[0])
    return profile, land_width


def cast_timber_ring(row, result):
    diameter = positive_mm(row["outside_diameter_mm"], "Outside diameter")
    height = positive_mm(row["height_mm"], "Connector height")
    thickness = positive_mm(row["thickness_mm"], "Wall thickness")
    radius = positive_mm(row["section_radius_mm"], "Section radius")
    width = row["cut_width_mm"]
    profile, land_width = rounded_timber_ring_profile(diameter, height, thickness, radius)
    angle = row["cut_angle_deg"]
    script = f'units("mm")\ncomponent = revolve({profile}, segs=128)'
    if width:
        width = positive_mm(width, "Tangential cut width")
        angle = positive_number(angle, "V cut angle")
        if not 44 <= angle <= 46:
            raise ValueError("The A4 cut must run at 45 degrees within one degree")
        script += timber_v_cut(diameter, height, thickness, width, angle)
    elif angle is not None:
        raise ValueError("The closed Type A4 ring has no cut angle")
    result.update(type="A4", outside_diameter_mm=diameter, height_mm=height, thickness_mm=thickness,
                  section_radius_mm=radius, end_land_width_mm=land_width,
                  cut_width_mm=width, cut_width_reference="Tangential projection" if width else None,
                  cut_angle_deg=angle, material="EN-GJL-150 or EN-GJL-200",
                  datum="Connector axis X = Y = 0 mm, lower face Z = 0 mm, interlock on +X when present",
                  representation="Type A4 timber ring with two rounded sides and a V interlock where specified")
    return script + "\n", result


def timber_v_cut(diameter, height, thickness, width, angle):
    if not 0 < angle < 90:
        raise ValueError("The V cut needs an acute angle to the circumference")
    half_height = height / 2
    slope = 1 / math.tan(math.radians(angle))
    spread = half_height * slope
    if (spread + width) / 2 >= diameter / 2 - thickness:
        raise ValueError("The V cut must fit within the ring span")
    apex = (spread - width) / 2
    end = apex - (half_height + 1) * slope
    seam = [(end, -1), (apex, half_height), (end, height + 1),
            (end + width, height + 1), (apex + width, half_height), (end + width, -1)]
    return f" | cut(extrude2d({seam}, 0, {diameter}) | rot(90,0,0) | rot(0,0,90))"


def rectangular_timber_ring(row, result):
    diameter = positive_mm(row["outside_diameter_mm"], "Outside diameter")
    height = positive_mm(row["height_mm"], "Connector height")
    thickness = positive_mm(row["thickness_mm"], "Strip thickness")
    width = positive_mm(row["cad_tangential_cut_mm"], "Selected tangential cut width")
    angle = positive_number(row["cad_cut_angle_deg"], "Selected V cut angle")
    outer = diameter / 2
    inner = outer - thickness
    profile = [(outer, 0), (outer, height), (inner, height), (inner, 0), (outer, 0)]
    script = f'units("mm")\ncomponent = revolve({profile}, segs=128)'
    script += timber_v_cut(diameter, height, thickness, width, angle)
    result.update(type="A5", outside_diameter_mm=diameter, height_mm=height, thickness_mm=thickness,
                  cad_tangential_cut_mm=width, cad_cut_angle_deg=angle, material="S235JRG1 steel strip",
                  datum="Connector axis X = Y = 0 mm, lower face Z = 0 mm, interlock on +X",
                  representation="Type A5 timber ring with a rectangular section and V interlock")
    return script + "\n", result


def split_timber_ring(row, result):
    diameter = positive_mm(row["outside_diameter_mm"], "Outside diameter")
    nominal = positive_mm(row["nominal_diameter_mm"], "Nominal connector diameter")
    height = positive_mm(row["height_mm"], "Connector height")
    thickness = positive_mm(row["thickness_mm"], "Strip thickness")
    length = positive_mm(row["tongue_length_mm"], "Tongue length")
    tongue = positive_mm(row["tongue_depth_mm"], "Tongue depth")
    slot = positive_mm(row["slot_depth_mm"], "Slot depth")
    gap = positive_mm(row["cad_side_clearance_mm"], "Selected side clearance")
    outer = diameter / 2
    if not tongue < slot < height or gap >= length or length / 2 + gap >= outer - thickness:
        raise ValueError("The tongue and slot must fit within the split ring")
    ring_type = row["type"]
    if ring_type == "A3":
        edge = positive_mm(row["milled_edge_radius_mm"], "Milled edge radius")
        straight = positive_mm(row["straight_height_mm"], "Straight central band height")
        profile = bevelled_timber_ring_profile(outer, height, thickness, straight, edge)
        edge_dimensions = {"milled_edge_radius_mm": edge, "straight_height_mm": straight}
        material = "Fe430A steel strip"
        sides = "double-bevelled sides"
    else:
        edge = positive_mm(row["cad_edge_radius_mm"], "Selected strip edge radius")
        if not 2 * edge < min(thickness, height):
            raise ValueError("The strip edge radius must fit within the ring section")
        inner = outer - thickness
        profile = []
        corners = ((outer - edge, edge, -90), (outer - edge, height - edge, 0),
                   (inner + edge, height - edge, 90), (inner + edge, edge, 180))
        for r, z, start in corners:
            for index in range(9):
                angle = math.radians(start + 90 * index / 8)
                profile.append((r + edge * math.cos(angle), z + edge * math.sin(angle)))
        edge_dimensions = {"cad_edge_radius_mm": edge}
        material = "Fe430 steel strip"
        sides = "parallel sides"
    profile.append(profile[0])

    left, right = -length / 2, length / 2
    tongue_low, tongue_high = (height - tongue) / 2, (height + tongue) / 2
    slot_low, slot_high = (height - slot) / 2, (height + slot) / 2
    seam = [(left, -1), (left, tongue_low), (right, tongue_low), (right, tongue_high),
            (left, tongue_high), (left, height + 1), (left + gap, height + 1),
            (left + gap, slot_high), (right + gap, slot_high), (right + gap, slot_low),
            (left + gap, slot_low), (left + gap, -1)]
    script = ('units("mm")\n'
              f"component = revolve({profile}, segs=128)"
              f" | cut(extrude2d({seam}, 0, {diameter}) | rot(90,0,0) | rot(0,0,90))\n")
    result.update(type=ring_type, nominal_diameter_mm=nominal, outside_diameter_mm=diameter,
                  height_mm=height, thickness_mm=thickness, tongue_length_mm=length,
                  tongue_depth_mm=tongue, slot_depth_mm=slot, cad_side_clearance_mm=gap,
                  **edge_dimensions, material=material,
                  datum="Connector axis X = Y = 0 mm, lower face Z = 0 mm, interlock on +X",
                  representation=f"Type {ring_type} split timber ring with {sides}, a tongue and a slot")
    return script, result


def bevelled_timber_ring_profile(outer, height, thickness, straight, edge):
    shoulder = (height + straight) / 2
    cap_z = height - edge
    half_wall = thickness / 2
    if not edge < half_wall or not shoulder < cap_z:
        raise ValueError("The milled ends must fit between the bevels and the straight band")
    # Find the tangent to the circular end from the outside shoulder.
    dz = shoulder - cap_z
    tangent = math.atan2(dz, half_wall) + math.acos(edge / math.hypot(half_wall, dz))
    middle = outer - half_wall
    cap_angles = [tangent + (math.pi - 2 * tangent) * index / 16 for index in range(17)]
    cap = [(middle + edge * math.cos(angle), cap_z + edge * math.sin(angle)) for angle in cap_angles]
    lower_shoulder = height - shoulder
    inner = outer - thickness
    return ([(outer, lower_shoulder), (outer, shoulder)] + cap
            + [(inner, shoulder), (inner, lower_shoulder)]
            + [(r, height - z) for r, z in reversed(cap)])


def retaining_ring(dimensions, size, standard):
    row, result = dimension_row(dimensions, standard, size, metric_thread=False)
    free_od_or_id = positive_mm(row["free_diameter_mm"], "Reference free diameter")
    height = positive_mm(row["thickness_mm"], "Thickness")
    width = positive_mm(row["back_width_mm"], "Ring width opposite gap")
    eccentricity = positive_mm(row["eccentricity_mm"], "Selected rim eccentricity")
    gap = positive_mm(row["gap_mm"], "Selected free gap")
    x = positive_mm(row["ear_center_x_mm"], "Selected ear centre X")
    y = positive_mm(row["ear_center_y_mm"], "Selected ear centre |Y|")
    ear = positive_mm(row["ear_radius_mm"], "Selected ear radius")
    hole = positive_mm(row["tool_hole_mm"], "Tool hole diameter")
    if hole / 2 >= ear or y - hole / 2 <= gap / 2 or 2 * eccentricity >= width:
        raise ValueError("The plier holes and gap must leave material on both retaining-ring ears")
    radius = free_od_or_id / 2
    cutter_z = -height
    cutter_length = 3 * height
    if standard == EXTERNAL_RING_STANDARD:
        outer = f"cyl({radius + width - eccentricity}, {height}, segs=96,z0=0) | move({-eccentricity},0,0)"
        inner = f"cyl({radius}, {cutter_length}, segs=96,z0={cutter_z})"
        representation = "Uninstalled external retaining ring with modeled ears and groove reference dimensions"
        reference_feature = "inside"
    else:
        outer = f"cyl({radius}, {height}, segs=96,z0=0)"
        inner_radius = positive_mm(radius - width + eccentricity, "Inner arc radius")
        inner = (f"cyl({inner_radius}, {cutter_length}, segs=96,z0={cutter_z})"
                 f" | move({eccentricity},0,0)")
        representation = "Uninstalled internal retaining ring with modeled ears and groove reference dimensions"
        reference_feature = "outside"
    script = f'units("mm")\ncomponent = {outer} | cut({inner})'
    for location in (-y, y):
        script += f" | union(cyl({ear}, {height}, segs=48, z0=0) | move({x},{location},0))"
    if standard == EXTERNAL_RING_STANDARD:
        script += f" | cut({inner})"
    for location in (-y, y):
        script += (f" | cut(cyl({hole / 2}, {cutter_length}, segs=48, z0={cutter_z})"
                   f" | move({x},{location},0))")
    extent = 2 * (radius + width + ear)
    script += f" | cut(box({extent}, {gap}, {cutter_length}, z0={cutter_z}) | move({extent / 2},0,0))\n"
    result.update(
        free_diameter_mm=free_od_or_id, reference_feature=reference_feature, thickness_mm=height,
        back_width_mm=width, eccentricity_mm=eccentricity, gap_mm=gap, tool_hole_mm=hole,
        groove_diameter_mm=positive_mm(row["groove_diameter_mm"], "Groove diameter"),
        groove_width_mm=positive_mm(row["groove_width_mm"], "Groove width"),
        datum="Ring centre X = Y = 0 mm, lower face Z = 0 mm, gap along +X",
        representation=representation,
    )
    return script, result


def tab_washer(row, result, height):
    diameter = positive_mm(row["outside_diameter_mm"], "Washer body diameter")
    hole = positive_mm(row["bore_mm"], "Bore diameter")
    width = positive_mm(row["tab_width_mm"], "Tab width")
    tip = positive_mm(row["tab_tip_mm"], "Bore center to tab tip")
    fillet = positive_mm(row["tab_root_radius_mm"], "Tab root radius")
    radius = diameter / 2
    half_width = width / 2
    if hole >= diameter or half_width >= radius:
        raise ValueError("The bore and tab must fit within the washer body")
    center_y = half_width + fillet
    center_x = math.sqrt((radius + fillet) ** 2 - center_y ** 2)
    if tip <= max(center_x, radius):
        raise ValueError("The tab tip must extend beyond the root fillet and washer body")
    junction = math.atan2(center_y, center_x)
    upper = [(tip, half_width)]
    for step in range(12):
        angle = -math.pi / 2 + (junction - math.pi / 2) * step / 12
        upper.append((center_x + fillet * math.cos(angle), center_y + fillet * math.sin(angle)))
    body = []
    for step in range(97):
        angle = junction + (2 * math.pi - 2 * junction) * step / 96
        body.append((radius * math.cos(angle), radius * math.sin(angle)))
    profile = upper + body + [(x, -y) for x, y in reversed(upper)]
    script = (
        'units("mm")\n'
        f"component = extrude2d({profile}, 0, {height})"
        f" | cut(cyl({hole / 2}, {2 * height}, segs=64, z0={-height / 2}))\n"
    )
    result.update(outside_diameter_mm=diameter, bore_mm=hole, thickness_mm=height,
                  tab_width_mm=width, tab_tip_mm=tip, tab_root_radius_mm=fillet,
                  datum="Bore centre X = Y = 0 mm, lower face Z = 0 mm, tab along +X",
                  representation="Flat long-tab locking washer before forming")
    return script, result


def insert_lock_nut(row, result, height, hex_radius, flats, bore):
    base = positive_mm(row["base_height_mm"], "Hex body height")
    collar = positive_mm(row["collar_diameter_mm"], "Collar diameter")
    insert_od = positive_mm(row["insert_outside_diameter_mm"], "Insert outside diameter")
    insert_id = positive_mm(row["insert_bore_mm"], "Insert bore")
    if not bore <= insert_id < insert_od < collar <= flats or base >= height:
        raise ValueError("The insert and collar must nest without blocking the metal bore")
    insert_height = height - base
    overlap = min(base, insert_height) / 4
    script = (
        'units("mm")\n'
        f"nut = cyl({hex_radius:.16g}, {base}, segs=6, z0=0)"
        f" | union(cyl({collar / 2}, {insert_height + overlap}, segs=64, z0={base - overlap}))"
        f" | cut(cyl({bore / 2}, {2 * height}, segs=64, z0={-height / 2}))"
        f" | cut(cyl({insert_od / 2}, {2 * insert_height}, segs=64, z0={base}))\n"
        f"insert = cyl({insert_od / 2}, {insert_height}, segs=64, z0={base})"
        f" | cut(cyl({insert_id / 2}, {2 * insert_height}, segs=64, z0={base - insert_height / 2}))\n"
    )
    result.update(thickness_mm=height, base_height_mm=base, collar_diameter_mm=collar,
                  insert_outside_diameter_mm=insert_od, insert_bore_mm=insert_id, bore_mm=bore,
                  representation="Thin prevailing-torque nut and separate non-metallic insert envelope",
                  datum="Lower bearing plane Z = 0 mm")
    return script, result


def cap_export_file_size(max_size):
    _, hard_limit = resource.getrlimit(resource.RLIMIT_FSIZE)
    limit = max_size if hard_limit == resource.RLIM_INFINITY else min(
        hard_limit, max_size
    )
    resource.setrlimit(resource.RLIMIT_FSIZE, (limit, hard_limit))


def generate_ifc(script, exporter, output, *, obj_mesh=None, export_limit=EXPORT_LIMIT_BYTES):
    if output.suffix.lower() != ".ifc":
        raise ValueError("Output path must end in .ifc")
    if output.exists():
        raise FileExistsError(f"Output already exists: {output}")
    free = shutil.disk_usage(output.parent).free
    mesh_bytes = len(obj_mesh) if obj_mesh is not None else 0
    # IFC uses longer indexed polygon and coordinate records than the source OBJ.
    max_size = max(export_limit, 16 * mesh_bytes)
    minimum_free = MIN_FREE_BYTES + 2 * max_size + mesh_bytes
    if free < minimum_free:
        raise OSError(
            f"{output.parent} has {free:,} free bytes. "
            f"Export needs {minimum_free:,} bytes before writing."
        )
    with tempfile.TemporaryDirectory(prefix=".component-", dir=output.parent) as scratch:
        scratch_path = Path(scratch)
        staged = scratch_path / "component.ifc"
        script_path = "-"
        if obj_mesh is not None:
            (scratch_path / "profile.obj").write_text(obj_mesh, encoding="ascii")
            model_path = scratch_path / "profile.sculta"
            script_path = str(model_path)
        candidates = script if isinstance(script, tuple) else (script,)
        for candidate in candidates:
            if shutil.disk_usage(output.parent).free < minimum_free:
                raise OSError("Free space is below the reserved IFC export allowance")
            if obj_mesh is not None:
                model_path.write_text(candidate or 'units("mm")\ncomponent = load("profile.obj")\n', encoding="ascii")
            process = subprocess.run(
                [exporter, "export", "--script", script_path, "--out", str(staged)],
                text=True,
                input=candidate if obj_mesh is None else None,
                stderr=subprocess.PIPE if len(candidates) > 1 else None,
                env={**os.environ, "TMPDIR": scratch},
                preexec_fn=lambda: cap_export_file_size(max_size),
                check=False,
            )
            if process.returncode == 0 or "degenerate triangle" not in (process.stderr or ""):
                break
            staged.unlink(missing_ok=True)
        if process.returncode:
            detail = f"\n{process.stderr.strip()}" if process.stderr else ""
            raise RuntimeError(f"Sculta IFC export failed with exit status {process.returncode}{detail}")
        free_after_export = shutil.disk_usage(output.parent).free
        if free_after_export < MIN_FREE_BYTES:
            raise OSError("Free space fell below 20 GB during export")
        # Publish on the same filesystem and fail if another run used the name.
        output.hardlink_to(staged)
    return {"path": str(output.parent), "before_bytes": free, "after_export_bytes": free_after_export}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dimensions", required=True, type=Path, help="Reviewed component size JSON")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List supported sizes and lengths from the dimension file")
    standards = {
        "hex-screw": (SCREW_STANDARD,), "hex-bolt": (BOLT_STANDARD, INCH_BOLT_STANDARD),
        "socket-cap-screw": (SOCKET_SCREW_STANDARD,),
        "countersunk-screw": (COUNTERSUNK_STANDARD, CURRENT_COUNTERSUNK_STANDARD), "button-screw": (BUTTON_STANDARD,),
        "cross-pan-screw": (PAN_STANDARD,),
        "slotted-pan-screw": (SLOTTED_PAN_STANDARD,),
        "hexalobular-pan-screw": (HEXALOBULAR_PAN_STANDARD,),
        "flat-point-set-screw": (SET_SCREW_STANDARD,), "cone-point-set-screw": (CONE_SET_SCREW_STANDARD,),
        "dog-point-set-screw": (DOG_SET_SCREW_STANDARD,),
        "cup-point-set-screw": (CUP_SET_SCREW_STANDARD,),
        "threaded-rod": (ROD_STANDARD,),
        "double-end-stud": (STUD_STANDARD,),
        "parallel-dowel-pin": (DOWEL_PIN_STANDARD,),
        "unhardened-parallel-pin": (UNHARDENED_PIN_STANDARD,),
        "tapped-dowel-pin": (TAPPED_DOWEL_PIN_STANDARD,),
        "unhardened-tapped-dowel-pin": (UNHARDENED_TAPPED_PIN_STANDARD,),
        "tapped-taper-pin": (TAPPED_TAPER_PIN_STANDARD,),
        "external-thread-taper-pin": (EXTERNAL_THREAD_TAPER_PIN_STANDARD,),
        "taper-pin": (TAPER_PIN_STANDARD,),
        "clevis-pin": (CLEVIS_PIN_STANDARD,),
        "headless-clevis-pin": (HEADLESS_CLEVIS_PIN_STANDARD,),
        "slotted-spring-pin": (SLOTTED_PIN_STANDARD,),
        "light-slotted-spring-pin": (LIGHT_SLOTTED_PIN_STANDARD,),
        "coiled-spring-pin": COILED_PIN_STANDARDS,
        "parallel-grooved-pin": (PARALLEL_GROOVED_PIN_STANDARD,),
        "taper-grooved-pin": TAPER_GROOVED_PIN_STANDARDS,
        "centre-grooved-pin": CENTRE_GROOVED_PIN_STANDARDS,
        "round-head-grooved-pin": (ROUND_HEAD_GROOVED_PIN_STANDARD,),
        "countersunk-head-grooved-pin": (COUNTERSUNK_HEAD_GROOVED_PIN_STANDARD,),
        "split-pin": (SPLIT_PIN_STANDARD,),
        "parallel-key": (PARALLEL_KEY_STANDARD,),
        "woodruff-key": (WOODRUFF_KEY_STANDARD,),
        "external-retaining-ring": (EXTERNAL_RING_STANDARD,),
        "internal-retaining-ring": (INTERNAL_RING_STANDARD,),
        "e-clip": (E_CLIP_STANDARD,),
        "wire-snap-ring": (SHAFT_WIRE_RING_STANDARD, BORE_WIRE_RING_STANDARD),
        "timber-ring-connector": (TIMBER_RING_STANDARD,),
        "timber-shear-plate": (TIMBER_RING_STANDARD,),
        "timber-block-connector": (TIMBER_RING_STANDARD,),
        "timber-toothed-plate": (TIMBER_RING_STANDARD,),
        "bearing-ball": (BEARING_BALL_STANDARD,),
        "cylindrical-roller": (CYLINDRICAL_ROLLER_STANDARD,),
        "needle-roller": (NEEDLE_ROLLER_STANDARD,),
        "tapered-roller": (TAPERED_ROLLER_SERIES,),
        "bearing-envelope": BEARING_STANDARDS,
        "pillow-block": (PILLOW_BLOCK_SERIES,),
        "die-spring": DIE_SPRING_STANDARDS,
        "square-flanged-bearing": (SQUARE_FLANGED_BEARING_SERIES,),
        "oval-flanged-bearing": (OVAL_FLANGED_BEARING_SERIES,),
        "round-flanged-bearing": (ROUND_FLANGED_BEARING_SERIES,),
        "wrapped-bush": (WRAPPED_BUSH_STANDARD,),
        "track-roller": (TRACK_ROLLER_SERIES,),
        "linear-bush": (LINEAR_BUSH_SERIES, OPEN_LINEAR_BUSH_SERIES, EWELLIX_OPEN_LINEAR_BUSH_SERIES,
                        FLANGED_LINEAR_BUSH_SERIES),
        "spherical-plain-bearing": (SPHERICAL_PLAIN_SERIES,),
        "rod-end": (FEMALE_ROD_END_SERIES, MALE_ROD_END_SERIES),
        "shaft-collar": (SHAFT_COLLAR_SERIES,),
        "clamp-collar": (CLAMP_COLLAR_SERIES, SPLIT_CLAMP_COLLAR_SERIES),
        "guide-rail": (GUIDE_RAIL_SERIES,),
        "guide-block": (GUIDE_BLOCK_SERIES,),
        "steel-bar": BAR_STANDARDS,
        "aluminium-bar": (ALIPLAST_SERIES,),
        "steel-tube": (STEEL_TUBE_STANDARD, COLD_FORMED_TUBE_STANDARD),
        "steel-open-section": OPEN_STEEL_STANDARDS,
        "aluminium-tube": (ALIPLAST_SERIES,),
        "aluminium-open-section": (ALIPLAST_SERIES,),
        "aluminium-t-slot": (T_SLOT_SERIES, ALUFAB_METRIC_T_SLOT_SERIES),
        "timber-section": (SOLID_TIMBER_STANDARD, SAWN_SOFTWOOD_STANDARD, GLULAM_STANDARD, LVL_STANDARD),
        "clt-panel": (CLT_PANEL_SERIES,),
        "lvl-panel": (LVL_PANEL_SERIES,),
        "welded-reinforcement-fabric": (WELDED_FABRIC_SERIES,),
        "din-rail": (DIN_RAIL_SERIES, IEC_TOP_HAT_RAIL_SERIES, C_SECTION_RAIL_SERIES, G_SECTION_RAIL_SERIES),
        "drywall-stud": (DRYWALL_STUD_SERIES,),
        "drywall-track": (DRYWALL_TRACK_SERIES,),
        "door-jamb-profile": (DOOR_JAMB_SERIES,),
        "ceiling-cd-profile": (CD_CEILING_SERIES,),
        "ceiling-ud-profile": (UD_CEILING_SERIES,),
        "drywall-hat-profile": (DRYWALL_HAT_SERIES,),
        "nail": (WIRE_NAIL_STANDARD, RING_NAIL_SERIES),
        "staple": (STAPLE_SERIES,),
        "wood-screw": (COACH_SCREW_STANDARD, WOOD_SCREW_SERIES),
        "lifting-eye-bolt": (LIFTING_EYE_BOLT_STANDARD,),
        "lifting-eye-nut": (LIFTING_EYE_NUT_STANDARD,),
        "forged-eye-bolt": (FORGED_EYE_BOLT_STANDARD,),
        "dee-shackle": (SHACKLE_STANDARD,),
        "wire-rope-thimble": (WIRE_ROPE_THIMBLE_STANDARD,),
        "solid-wire-rope-thimble": (SOLID_THIMBLE_STANDARD,),
        "oval-wire-rope-ferrule": (OVAL_WIRE_ROPE_FERRULE_STANDARD,),
        "wire-rope-grip": (WIRE_ROPE_GRIP_DESIGN_1_STANDARD,),
        "standard-tube-clamp-body": (STANDARD_TUBE_CLAMP_BODY_STANDARD,),
        "heavy-tube-clamp-body": (HEAVY_TUBE_CLAMP_BODY_STANDARD,),
        "twin-tube-clamp-body": (TWIN_TUBE_CLAMP_BODY_STANDARD,),
        "worm-hose-clamp": (WORM_HOSE_CLAMP_STANDARD,),
        "bow-shackle": (SHACKLE_STANDARD,),
        "open-turnbuckle-body": (OPEN_TURNBUCKLE_STANDARD,),
        "closed-turnbuckle-body": (CLOSED_TURNBUCKLE_STANDARD,),
        "hex-turnbuckle-body": (HEX_TURNBUCKLE_STANDARD,),
        "turnbuckle-weld-stud": (TURNBUCKLE_STUD_STANDARD,),
        "anchor-rod": (ANCHOR_ROD_STANDARD,),
        "shear-stud": (SHEAR_STUD_STANDARD,),
        "partially-threaded-arc-stud": (PARTIAL_ARC_STUD_STANDARD,),
        "fully-threaded-arc-stud": (FULL_ARC_STUD_STANDARD,),
        "virtually-threaded-arc-stud": (VIRTUAL_FULL_ARC_STUD_STANDARD,),
        "reduced-shaft-arc-stud": (REDUCED_ARC_STUD_STANDARD,),
        "unthreaded-arc-stud": (PLAIN_ARC_STUD_STANDARD,),
        "internally-threaded-arc-stud": (INTERNAL_ARC_STUD_STANDARD,),
        "u-rebar": (BENT_REBAR_STANDARD,),
        "l-rebar": (L_REBAR_STANDARD,),
        "hv-assembly": (HV_ASSEMBLY_STANDARD,),
        "hr-assembly": (HR_ASSEMBLY_STANDARD,),
        "hr-countersunk-bolt": (HR_COUNTERSUNK_STANDARD,),
        "hv-fit-bolt": (HV_FIT_BOLT_STANDARD,),
        "hrc-cup-head-bolt": (HRC_BOLT_STANDARD,),
        "rebar": (REBAR_STANDARD,),
        "solid-rivet": (UNIVERSAL_RIVET_DRAWING, FLUSH_RIVET_DRAWING),
        "blind-rivet": (BLIND_RIVET_SERIES,),
        "open-blind-rivet": (OPEN_BLIND_RIVET_STANDARD, COUNTERSUNK_BLIND_RIVET_STANDARD,
                             STEEL_OPEN_BLIND_RIVET_STANDARD, STEEL_COUNTERSUNK_BLIND_RIVET_STANDARD),
        "closed-blind-rivet": (CLOSED_BLIND_RIVET_STANDARD, COUNTERSUNK_CLOSED_BLIND_RIVET_STANDARD,
                               ALUMINIUM_CLOSED_BLIND_RIVET_STANDARD),
        "aircraft-bolt": (AIRFRAME_BOLT_SERIES, CLOSE_BOLT_DRAWING),
        "aircraft-screw": (AIRCRAFT_SCREW_DRAWING, FLUSH_AIRCRAFT_SCREW_DRAWING),
        "precision-dowel": (PRECISION_DOWEL_DRAWING,),
        "aircraft-locknut": (AIRCRAFT_LOCKNUT_DRAWING,),
        "nutplate": (NUTPLATE_DRAWING, CORNER_NUTPLATE_DRAWING, REDUCED_NUTPLATE_DRAWING),
        "key-locked-insert": KEY_LOCKED_INSERT_DRAWINGS,
        "helical-insert": HELICAL_INSERT_DRAWINGS,
        "floating-nutplate": (FLOATING_NUTPLATE_DRAWING, ONE_LUG_FLOATING_NUTPLATE_DRAWING),
        "hex-nut": (NUT_STANDARD, FLANGE_NUT_STANDARD, CASTLE_NUT_STANDARD, LOCK_NUT_STANDARD,
                    INCH_NUT_STANDARD),
        "plain-washer": (WASHER_STANDARD, LARGE_WASHER_STANDARD, INCH_WASHER_STANDARD,
                         HARDENED_WASHER_STANDARD, AIRCRAFT_WASHER_STANDARD, CLEVIS_WASHER_STANDARD),
        "countersunk-washer": (COUNTERSUNK_WASHER_DRAWING,),
        "beveled-washer": (HARDENED_WASHER_STANDARD,),
        "direct-tension-indicator": (DIRECT_TENSION_INDICATOR_STANDARD,),
        "dti-face-washer": (DIRECT_TENSION_INDICATOR_STANDARD,),
        "o-ring": (O_RING_STANDARD,),
        "radial-shaft-seal": (RADIAL_SHAFT_SEAL_SERIES,),
        "roller-chain": (ROLLER_CHAIN_SERIES,ANSI_CHAIN_SERIES),
        "roller-chain-sprocket": (ROLLER_CHAIN_SERIES,ANSI_CHAIN_SERIES),
        "v-belt-pulley": (V_BELT_PULLEY_STANDARD,),
        "v-ribbed-pulley": (V_RIBBED_PULLEY_STANDARD,),
        "v-ribbed-belt": (V_RIBBED_PULLEY_STANDARD,),
        "open-timing-belt": (OPEN_TIMING_BELT_STANDARD,),
        "profile-g-belt": (PROFILE_G_BELT_STANDARD,),
        "profile-g-pulley": (PROFILE_G_PULLEY_STANDARD,),
        "profile-h-belt": (PROFILE_H_BELT_STANDARD,),
        "imperial-timing-belt": (IMPERIAL_TIMING_BELT_STANDARD,),
        "imperial-timing-pulley": (IMPERIAL_TIMING_PULLEY_STANDARD,),
        "spur-gear": (SPUR_GEAR_STANDARD,),
        "straight-gear-rack": (STRAIGHT_GEAR_RACK_STANDARD,),
        "castor-top-plate": (CASTOR_PLATE_STANDARD,HIGHER_SPEED_CASTOR_PLATE_STANDARD),
        "castor-solid-stem": (CASTOR_STEM_STANDARD,),
        "industrial-castor-wheel": (CASTOR_WHEEL_STANDARD,),
        "industrial-castor": (HIGHER_SPEED_CASTOR_PLATE_STANDARD,),
        "plate-flange": (PLATE_FLANGE_STANDARD,),
        "blind-flange": (BLIND_FLANGE_STANDARD,),
        "welding-neck-flange": (WELDING_NECK_FLANGE_STANDARD,),
        "slip-on-flange": (SLIP_ON_FLANGE_STANDARD,),
        "socket-welding-flange": (SOCKET_WELD_FLANGE_STANDARD,),
        "lapped-joint-flange": (LAPPED_JOINT_FLANGE_STANDARD,),
        "flat-gasket": (FLAT_GASKET_SERIES, FULL_FACE_GASKET_SERIES, TONGUE_GROOVE_GASKET_SERIES,
                        SPIGOT_RECESS_GASKET_SERIES),
        "ring-joint-gasket": (TYPE_R_GASKET_STANDARD, TYPE_RX_GASKET_STANDARD, TYPE_BX_GASKET_STANDARD),
        "spiral-wound-gasket": SPIRAL_WOUND_GASKET_STANDARDS,
        "grooved-metal-gasket": GROOVED_METAL_GASKET_STANDARDS,
        "butt-weld-elbow": (LONG_RADIUS_ELBOW_STANDARD, SHORT_RADIUS_ELBOW_STANDARD,
                            THREE_D_RADIUS_ELBOW_STANDARD),
        "butt-weld-return": (LONG_RADIUS_RETURN_STANDARD, SHORT_RADIUS_RETURN_STANDARD),
        "butt-weld-tee": (STRAIGHT_TEE_STANDARD, REDUCING_TEE_STANDARD),
        "butt-weld-cross": (STRAIGHT_CROSS_STANDARD,),
        "butt-weld-reducer": (BUTT_WELD_REDUCER_STANDARD,),
        "butt-weld-cap": (BUTT_WELD_CAP_STANDARD,),
        "lap-joint-stub-end": (LAP_JOINT_STUB_END_STANDARD,),
        "socket-weld-coupling": (SOCKET_WELD_COUPLING_STANDARD,),
        "socket-weld-cap": (SOCKET_WELD_CAP_STANDARD,),
        "socket-weld-elbow": (SOCKET_WELD_ELBOW_STANDARD,),
        "malleable-threaded-elbow": (MALLEABLE_THREADED_ELBOW_STANDARD,),
        "malleable-threaded-junction": (MALLEABLE_THREADED_ELBOW_STANDARD,),
        "malleable-threaded-coupling": (MALLEABLE_THREADED_ELBOW_STANDARD,),
        "malleable-threaded-cap": (MALLEABLE_THREADED_ELBOW_STANDARD,),
        "square-pipe-plug": (SQUARE_PIPE_PLUG_STANDARD,),
        "lug-pipe-plug": (LUG_PIPE_PLUG_STANDARD,),
        "countersunk-pipe-plug": (COUNTERSUNK_PIPE_PLUG_STANDARD,),
        "reducing-pipe-bushing": (REDUCING_PIPE_BUSHING_STANDARD,),
        "pipe-locknut": (PIPE_LOCKNUT_STANDARD,),
        "socket-weld-tee": (SOCKET_WELD_TEE_STANDARD,),
        "socket-weld-cross": (SOCKET_WELD_CROSS_STANDARD,),
        "spring-washer": (SPRING_WASHER_DRAWING, CONICAL_WASHER_STANDARD),
        "disc-spring": (DISC_SPRING_STANDARD,),
        "bearing-locknut": (BEARING_LOCKNUT_STANDARD, CLIP_LOCKNUT_STANDARD),
        "bearing-locking-clip": (CLIP_LOCKNUT_STANDARD,),
        "bearing-lockwasher": (BEARING_LOCKWASHER_STANDARD,),
        "tooth-washer": TOOTH_WASHER_STANDARDS,
        "tab-washer": (TAB_WASHER_STANDARD,),
    }
    for name, options in standards.items():
        component = commands.add_parser(name, help=f"Generate an IFC for {' or '.join(options)}")
        component.add_argument("--size", required=True, help="Designation in the dimension file")
        if name == "dog-point-set-screw":
            component.add_argument("--dog-length-mm", type=float, help="Point projection within the tabulated range")
        if name == "countersunk-screw":
            component.add_argument("--fully-threaded", action="store_true",
                                   help="Choose the fully threaded option of the 2026 recipe")
        if name in ("open-blind-rivet", "closed-blind-rivet"):
            component.add_argument("--length-mm", type=float, required=True, help="Nominal under-head sleeve length")
            component.add_argument("--mandrel-projection-mm", type=float, help="Mandrel projection above the head")
        if name in ("spherical-plain-bearing", "rod-end"):
            component.add_argument("--tilt-deg", type=float, default=0, help="Inner ring tilt about Y")
        if name == "shaft-collar":
            component.add_argument("--tip-clearance-mm", type=float, default=0.1,
                                   help="Distance from the working bore to the screw tip")
        if name in ("nail", "shear-stud"):
            component.add_argument("--head-diameter-mm", type=float, help="Head diameter option from the drawing")
        if name == "wood-screw":
            component.add_argument("--thread-length-mm", type=float, help="Partial thread length when the recipe permits it")
        if name == "lifting-eye-bolt":
            component.add_argument("--shank-length-mm", type=float, help="Shank length within the tabulated tolerance")
            component.add_argument("--relief-length-mm", type=float, help="Under-collar relief length up to the tabulated maximum")
            component.add_argument("--relief-diameter-mm", type=float, help="Under-collar relief diameter within the tabulated limits")
        if name == "lifting-eye-nut":
            component.add_argument("--bore-mode", choices=("minor","major"), default="minor",
                                   help="Smooth basic minor-diameter bore or major-diameter envelope")
        if name == "forged-eye-bolt":
            component.add_argument("--eye-opening-mm", type=float, help="Clear eye diameter, at least the tabulated minimum")
            component.add_argument("--eye-section-mm", type=float, help="Round eye section diameter, at most the tabulated maximum")
            component.add_argument("--collar-diameter-mm", type=float, help="Collar diameter, at least the tabulated minimum")
            component.add_argument("--collar-thickness-mm", type=float, help="Thickness of the cylindrical base below the crown")
            component.add_argument("--runout-radius-mm", type=float, help="Collar recess and run-out radius")
        if name in ("dee-shackle","bow-shackle"):
            component.add_argument("--body-diameter-mm", type=float)
            component.add_argument("--pin-diameter-mm", type=float)
            component.add_argument("--eye-gap-mm", type=float)
            component.add_argument("--eye-diameter-mm", type=float)
            component.add_argument("--inside-length-mm", type=float)
            component.add_argument("--clearance-bore-mm", type=float)
            component.add_argument("--pin-type", choices=("V","W","X","Y"), default="W")
        if name == "bow-shackle":
            component.add_argument("--bow-radius-mm", type=float, help="Inner crown radius, at least the tabulated minimum")
        if name == "open-turnbuckle-body":
            component.add_argument("--length-mm", type=float)
            component.add_argument("--end-diameter-mm", type=float)
            component.add_argument("--frame-width-mm", type=float)
            component.add_argument("--window-width-mm", type=float)
            component.add_argument("--rail-depth-mm", type=float)
            component.add_argument("--thread-depth-mm", type=float)
            component.add_argument("--end-length-mm", type=float)
            component.add_argument("--bore-mode", choices=("minor","major"), default="minor")
        if name == "closed-turnbuckle-body":
            component.add_argument("--length-mm", type=float)
            component.add_argument("--outer-diameter-mm", type=float)
            component.add_argument("--wall-thickness-mm", type=float)
            component.add_argument("--end-diameter-mm", type=float)
            component.add_argument("--thread-depth-mm", type=float)
            component.add_argument("--inspection-offset-mm", type=float)
            component.add_argument("--wrench-hole-mm", type=float)
            component.add_argument("--inspection-hole-mm", type=float)
            component.add_argument("--bore-mode", choices=("minor","major"), default="minor")
        if name == "hex-turnbuckle-body":
            component.add_argument("--length-mm", type=float)
            component.add_argument("--across-flats-mm", type=float)
            component.add_argument("--thread-depth-mm", type=float)
            component.add_argument("--relief-diameter-mm", type=float)
            component.add_argument("--inspection-offset-mm", type=float)
            component.add_argument("--inspection-hole-mm", type=float)
            component.add_argument("--bore-mode", choices=("minor","major"), default="minor")
        if name == "turnbuckle-weld-stud":
            component.add_argument("--length-mm", type=float)
            component.add_argument("--thread-length-mm", type=float)
            component.add_argument("--runout-mm", type=float)
            component.add_argument("--hand", choices=("left","right"), default="right")
            component.add_argument("--thread-geometry", choices=("envelope","helical"), default="envelope")
        if name == "partially-threaded-arc-stud":
            component.add_argument("--length-mm", type=float, required=True, help="Installed-length designation from Table 5")
            component.add_argument("--state", choices=("before","after"), default="after")
            component.add_argument("--neck-diameter-mm", type=float)
            component.add_argument("--tip-angle-deg", type=float)
            component.add_argument("--stock-length-mm", type=float)
            component.add_argument("--collar-diameter-mm", type=float)
            component.add_argument("--collar-height-mm", type=float)
            component.add_argument("--thread-length-mm", type=float, help="Specify the agreed thread length for a custom selection")
        if name in ("fully-threaded-arc-stud","virtually-threaded-arc-stud","reduced-shaft-arc-stud","unthreaded-arc-stud","internally-threaded-arc-stud"):
            component.add_argument("--length-mm", type=float, required=True, help="Nominal installed length from the dimension table")
            component.add_argument("--state", choices=("before","after"), default="after")
            component.add_argument("--tip-angle-deg", type=float)
            component.add_argument("--stock-length-mm", type=float)
            component.add_argument("--collar-diameter-mm", type=float)
            component.add_argument("--collar-height-mm", type=float)
            component.add_argument("--agreed-length", action="store_true", help="Use a custom installed length under Section 6.1")
        if name in ("virtually-threaded-arc-stud","reduced-shaft-arc-stud"):
            component.add_argument("--neck-diameter-mm", type=float)
        if name == "reduced-shaft-arc-stud":
            component.add_argument("--shallow-ferrule", action="store_true", help="Use a Table 6 shallow-ferrule shaft length")
        if name in ("unthreaded-arc-stud","internally-threaded-arc-stud"):
            component.add_argument("--diameter-mm", type=float, help="Actual diameter within the shaft tolerance")
        if name == "internally-threaded-arc-stud":
            component.add_argument("--bore-mode", choices=("minor","major"), default="minor")
        if name == "wire-rope-thimble":
            component.add_argument("--eye-width-mm", type=float)
            component.add_argument("--eye-length-mm", type=float)
            component.add_argument("--included-angle-deg", type=float, default=42)
            component.add_argument("--groove-width-mm", type=float)
            component.add_argument("--groove-depth-mm", type=float)
            component.add_argument("--wall-thickness-mm", type=float)
            component.add_argument("--joint-gap-mm", type=float)
            component.add_argument("--end", choices=("pointed","truncated"), default="pointed")
            component.add_argument("--truncation-mm", type=float, help="Truncation plane below the virtual inner apex")
        if name == "solid-wire-rope-thimble":
            component.add_argument("--outside-width-mm", type=float)
            component.add_argument("--outside-length-mm", type=float)
            component.add_argument("--groove-width-mm", type=float)
            component.add_argument("--groove-depth-mm", type=float)
            component.add_argument("--pin-bore-mm", type=float)
            component.add_argument("--body-width-mm", type=float)
            component.add_argument("--heel-width-mm", type=float)
            component.add_argument("--rotation-resistant-rope", action="store_true",
                                   help="Apply Annex A width guidance for rotation-resistant ropes")
        if name == "oval-wire-rope-ferrule":
            component.add_argument("--length-mm", type=float)
            component.add_argument("--bore-minor-mm", type=float)
            component.add_argument("--bore-major-mm", type=float)
            component.add_argument("--wall-mm", type=float)
        if name == "wire-rope-grip":
            component.add_argument("--bridge-base-mm", type=float, help="Bridge base above the leg tips")
        if name in ("standard-tube-clamp-body","heavy-tube-clamp-body","twin-tube-clamp-body"):
            component.add_argument("--surface", choices=("profiled","smooth"), default="profiled")
            component.add_argument("--mounting-bore-mm", type=float)
        if name == "twin-tube-clamp-body":
            component.add_argument("--second-diameter-mm", type=float, help="Defaults to the first tube diameter")
        if name == "worm-hose-clamp":
            component.add_argument("--installed-diameter-mm", type=float)
            component.add_argument("--band-thickness-mm", type=float)
            component.add_argument("--screw-flats-mm", type=float)
        if name == "floating-nutplate":
            component.add_argument("--float-x-in", type=float, default=0.0, help="Offset along the rivet line")
            component.add_argument("--float-y-in", type=float, default=0.0, help="Offset across the rivet line")
        if name in ("headless-clevis-pin", "clevis-pin"):
            component.add_argument("--split-hole-mm", type=float, help="Optional type B split-pin hole diameter")
        if name == "headless-clevis-pin":
            component.add_argument("--hole-spacing-mm", type=float, help="Optional type B split-pin hole spacing")
        if name == "clevis-pin":
            component.add_argument("--hole-axis-mm", type=float, help="Optional type B hole position from the head bearing face")
        if name == "unhardened-parallel-pin":
            component.add_argument("--fit", choices=("m6", "h8"), default="m6", help="Shaft tolerance class")
        if name in ("unhardened-parallel-pin", "unhardened-tapped-dowel-pin"):
            component.add_argument("--material", choices=("St", "A1"), default="St",
                                   help="St for unhardened steel or A1 for austenitic stainless steel")
        if name in ("slotted-spring-pin", "light-slotted-spring-pin", "coiled-spring-pin"):
            component.add_argument("--material", choices=("St", "A", "C"), default="St",
                                   help="St for steel, A for austenitic or C for martensitic stainless steel")
        if name in ("slotted-spring-pin", "light-slotted-spring-pin"):
            component.add_argument("--chamfer-ends", type=int, choices=(1, 2), default=2,
                                   help="One chamfer is permitted from nominal diameter 10 mm")
        if name == "parallel-dowel-pin":
            component.add_argument("--material-form", choices=("A", "B", "C1"),
                                   help="A for through-hardened steel, B for case-hardened steel, C1 for stainless steel")
        if name == "taper-pin":
            component.add_argument("--pin-type", choices=("A", "B"), help="A for ground or B for turned")
        if name == "steel-bar":
            component.add_argument("--corner-radius-mm", type=float,
                                   help="Optional longitudinal corner radius for square and hexagonal bars")
        if name == "cylindrical-roller":
            component.add_argument("--corner-radius-mm", type=float,
                                   help="Choose the circular end corner within the size's tabulated limits")
        if name in ("round-head-grooved-pin", "countersunk-head-grooved-pin"):
            component.add_argument("--point-form", choices=("A", "B"), default="A",
                                   help="A for chamfer point or B for pilot point")
        if name == "disc-spring":
            component.add_argument("--deflection-mm", type=float, default=0.0,
                                   help="Reduce the free height by this geometric displacement")
        if name == "plain-washer":
            component.add_argument("--washer-form", choices=("circular", "clipped", "extra-thick"),
                                   help="Choose the form in an ASTM F436/F436M washer recipe")
        if name == "beveled-washer":
            component.add_argument("--transverse-width-mm", type=float,
                                   help="Extend the width across the slope for a rectangular washer")
        if name == "direct-tension-indicator":
            component.add_argument("--property-designation", choices=("H8", "H10"), default="H10")
            component.add_argument("--protrusion-count", type=int, default=6)
            component.add_argument("--protrusion-height-mm", type=float, default=1.2)
        if name == "radial-shaft-seal":
            component.add_argument("--design", choices=("HMS5", "HMSA10"), default="HMS5")
            component.add_argument("--compound", choices=("RG", "V"), default="RG")
        if name == "roller-chain":
            component.add_argument("--links", type=int, required=True, help="Number of complete pitches in the straight segment")
            component.add_argument("--start-link", choices=("inner", "outer"), default="outer")
        if name == "roller-chain-sprocket":
            component.add_argument("--teeth", type=int, required=True)
            component.add_argument("--bore-mm", type=float, required=True, help="Finished bore diameter; use zero for an unbored blank")
            component.add_argument("--tip-diameter-mm", type=float, help="Optional tip diameter within the ISO 606 limits")
        if name in ("v-belt-pulley", "v-ribbed-pulley"):
            diameter_flag = "--datum-diameter-mm" if name == "v-belt-pulley" else "--effective-diameter-mm"
            component.add_argument(diameter_flag, type=float, required=True)
            component.add_argument("--grooves", type=int, required=True)
            component.add_argument("--bore-mm", type=float, required=True, help="Use zero for an unbored blank")
            component.add_argument("--face-margin-mm", type=float, help="Groove centre to end face, defaults to the standard minimum")
        if name == "v-ribbed-belt":
            component.add_argument("--effective-length-mm", type=float, required=True)
            component.add_argument("--ribs", type=int, required=True)
            component.add_argument("--mounted-diameter-mm", type=float,
                                   help="Optional effective diameter of the two equal pulleys")
        if name == "open-timing-belt":
            component.add_argument("--width-mm", type=float, required=True)
            cut = component.add_mutually_exclusive_group(required=True)
            cut.add_argument("--length-mm", type=float)
            cut.add_argument("--teeth", type=int, help="Cut length expressed as a whole number of pitches")
            component.add_argument("--layout", choices=("single", "double-aligned", "double-staggered"), default="single")
            component.add_argument("--height-mm", type=float, help="Select a listed overall height")
        if name in ("profile-g-belt", "profile-h-belt", "imperial-timing-belt"):
            component.add_argument("--width-mm", type=float, required=True)
            component.add_argument("--teeth", type=int, required=True)
        if name == "imperial-timing-belt":
            component.add_argument("--layout", choices=("single", "double-aligned", "double-staggered"), default="single")
        if name in ("profile-g-pulley", "imperial-timing-pulley"):
            component.add_argument("--width-mm", type=float, required=True, help="Nominal width designation")
            component.add_argument("--teeth", type=int, required=True)
            component.add_argument("--bore-mm", type=float, required=True, help="Use zero for an unbored blank")
            component.add_argument("--face-width-mm", type=float)
            component.add_argument("--flanges", choices=(0,1,2), type=int, default=0)
            component.add_argument("--guide-flange-mm", nargs=2, type=float, metavar=("DIAMETER","THICKNESS"))
        if name == "imperial-timing-pulley":
            component.add_argument("--floor-radius-mm", type=float, help="Defaults to the maximum groove floor radius")
            component.add_argument("--groove", choices=("straight","involute"), default="straight")
        if name == "spur-gear":
            component.add_argument("--module-mm", type=float, required=True)
            component.add_argument("--teeth", type=int, required=True)
            component.add_argument("--face-width-mm", type=float, required=True)
            component.add_argument("--bore-mm", type=float, default=0)
            component.add_argument("--profile-shift", type=float, default=0, help="Dimensionless profile shift coefficient")
            component.add_argument("--tooth-thinning-mm", type=float, default=0, help="Tooth thickness reduction at the reference circle")
        if name == "straight-gear-rack":
            component.add_argument("--module-mm", type=float, required=True)
            component.add_argument("--face-width-mm", type=float, required=True)
            component.add_argument("--backing-mm", type=float, required=True, help="Rack thickness below the tooth roots")
            cut = component.add_mutually_exclusive_group(required=True)
            cut.add_argument("--length-mm", type=float)
            cut.add_argument("--teeth", type=int, help="Whole pitch count used to set the cut length")
            component.add_argument("--tooth-phase", type=float, default=0, help="Tooth phase at the first cut, expressed in pitches")
            component.add_argument("--tooth-thinning-mm", type=float, default=0, help="Tooth thickness reduction at the reference line")
        if name == "castor-top-plate":
            component.add_argument("--thickness-mm", type=float, required=True)
            component.add_argument("--bolt-mm", type=float, help="Nominal fixing bolt diameter")
            component.add_argument("--wheel-mm", type=float, help="Wheel diameter, checked against the selected class where specified")
            component.add_argument("--slot-span-mm", type=float, default=0, help="Distance between slot end centres")
            component.add_argument("--corner-radius-mm", type=float, default=0)
        if name == "castor-solid-stem":
            component.add_argument("--stem-mm", type=float, help="Nominal stem diameter")
            component.add_argument("--actual-mm", type=float, help="Stem diameter within the nominal tolerance")
            component.add_argument("--length-mm", type=float, help="Length above the collar, defaults to the standard minimum")
            component.add_argument("--collar-mm", nargs=2, type=float, metavar=("DIAMETER","THICKNESS"))
            component.add_argument("--cross-hole", choices=("none","plain","threaded"), default="none")
            component.add_argument("--hole-mm", type=float, help="Plain cross-hole diameter")
            component.add_argument("--hole-centre-mm", type=float, help="Cross-hole height above the collar")
        if name == "industrial-castor-wheel":
            component.add_argument("--hub-width-mm", type=float, help="Nominal hub width from Table 4")
            component.add_argument("--axle-mm", type=float, help="Nominal axle diameter from Table 4")
            component.add_argument("--actual-diameter-mm", type=float)
            component.add_argument("--actual-hub-width-mm", type=float)
            component.add_argument("--tread-width-mm", type=float)
            component.add_argument("--tread-depth-mm", type=float)
            component.add_argument("--hub-diameter-mm", type=float)
            component.add_argument("--shoulder-radius-mm", type=float)
        if name == "industrial-castor":
            component.add_argument("--wheel-dimensions", type=Path, required=True, help="ISO 22884 wheel recipe file")
            component.add_argument("--wheel-mm", type=float, required=True, help="Nominal wheel diameter")
            component.add_argument("--mode", choices=("fixed","swivel"), default="swivel")
            component.add_argument("--bolt-mm", type=float)
            component.add_argument("--hub-width-mm", type=float)
            component.add_argument("--axle-mm", type=float)
            component.add_argument("--plate-thickness-mm", type=float, default=8)
            component.add_argument("--fork-thickness-mm", type=float, default=6)
            component.add_argument("--running-clearance-mm", type=float, default=2)
            component.add_argument("--slot-span-mm", type=float, default=0)
            component.add_argument("--corner-radius-mm", type=float, default=0)
            component.add_argument("--overall-height-mm", type=float)
            component.add_argument("--offset-mm", type=float)
            component.add_argument("--swivel-height-mm", type=float)
            component.add_argument("--swivel-angle-deg", type=float, default=0)
        if name in ("plate-flange", "blind-flange"):
            component.add_argument("--facing", choices=("A", "B1", "B2"), help="Jointing face, defaults by PN")
            component.add_argument("--bolt-holes", type=int, help="Use a documented alternate bolt hole count")
            if name == "plate-flange":
                component.add_argument("--bore-mm", type=float, help="Required where the table leaves the bore to purchaser")
        if name == "welding-neck-flange":
            component.add_argument("--bore-mm", type=float, help="Mating pipe inside diameter, required for purchaser-specified bores")
            component.add_argument("--weld-end", choices=("prepared", "square"), default="prepared",
                                   help="Choose the no-backing-ring profile or square unprepared stock")
            component.add_argument("--facing", choices=("RF", "FF", "RTJ"), default="RF",
                                   help="Choose raised face, flat face, or ring joint where listed")
        if name == "slip-on-flange":
            component.add_argument("--bore-mm", type=float, help="Defaults to the tabulated minimum slip-on bore")
        if name == "socket-welding-flange":
            component.add_argument("--bore-mm", type=float, help="Required where the table assigns the bore to the purchaser")
            component.add_argument("--socket-mm", type=float, help="Socket diameter, defaults to the tabulated diameter")
        if name == "lapped-joint-flange":
            component.add_argument("--bore-mm", type=float, help="Defaults to the tabulated minimum lapped flange bore")
            component.add_argument("--hub-taper-deg", type=float, default=0, help="Hub taper angle from 0 to 7 degrees")
        if name in ("slip-on-flange","socket-welding-flange"):
            component.add_argument("--hub-taper-deg", type=float, default=0, help="Hub taper angle from 0 to 7 degrees")
            component.add_argument("--facing", choices=("RF","FF","RTJ"), default="RF")
        if name == "flat-gasket":
            component.add_argument("--thickness-mm", type=float, required=True)
            component.add_argument("--material", help="Optional KLINGERSIL material code")
        if name == "ring-joint-gasket":
            component.add_argument("--section", choices=("octagonal", "oval"), default="octagonal")
            component.add_argument("--corner-radius-fraction", type=float,
                                   help="Type BX only, enter a fraction from 0.08 to 0.12")
        if name == "spiral-wound-gasket":
            component.add_argument("--filler", choices=("graphite", "ptfe"), default="graphite")
            component.add_argument("--inner-ring", choices=("include", "omit"), default="include")
            component.add_argument("--winding-thickness-mm", type=float)
            component.add_argument("--ring-thickness-mm", type=float)
        if name == "grooved-metal-gasket":
            component.add_argument("--covering", choices=("graphite", "ptfe", "vermiculite", "mica"), default="graphite")
            component.add_argument("--core-thickness-mm", type=float)
            component.add_argument("--covering-thickness-mm", type=float)
            component.add_argument("--centering-thickness-mm", type=float)
            component.add_argument("--groove-pitch-mm", type=float)
            component.add_argument("--groove-depth-mm", type=float)
        if name == "butt-weld-elbow":
            component.add_argument("--angle-deg", type=int, choices=(45, 90), required=True)
        if name in ("butt-weld-elbow", "butt-weld-return", "butt-weld-tee", "butt-weld-cross"):
            component.add_argument("--wall-mm", type=float, required=True, help="Nominal wall thickness at the weld ends")
        if name == "butt-weld-tee":
            component.add_argument("--outlet-mm", type=float, help="Optional outlet center-to-end where the table allows it")
            component.add_argument("--outlet-wall-mm", type=float, help="Optional reducing outlet wall thickness")
        if name == "butt-weld-reducer":
            component.add_argument("--wall-mm", type=float, required=True, help="Nominal large-end wall thickness")
            component.add_argument("--small-wall-mm", type=float, help="Defaults to the large-end wall thickness")
            component.add_argument("--alignment", choices=("concentric", "eccentric"), default="concentric")
        if name == "butt-weld-cap":
            component.add_argument("--wall-mm", type=float, required=True, help="Nominal wall thickness")
            component.add_argument("--length-mm", type=float, help="Agreed cap length where Table 6.1-10 has no fixed value")
        if name == "lap-joint-stub-end":
            component.add_argument("--pattern", choices=("short","long"), required=True)
            component.add_argument("--wall-mm", type=float, required=True, help="Nominal pipe wall thickness")
            component.add_argument("--length-mm", type=float, help="Agreed overall length at or above the pattern length")
            component.add_argument("--lap-thickness-mm", type=float, help="Defaults to the selected pipe wall thickness")
            component.add_argument("--lap-diameter-mm", type=float, help="Lap diameter within the table tolerance")
            component.add_argument("--fillet-radius-mm", type=float, help="Lap fillet radius within the table tolerance")
            component.add_argument("--weld-end", choices=("prepared","square"), default="prepared")
        if name in ("socket-weld-coupling", "socket-weld-cap", "socket-weld-elbow", "socket-weld-tee", "socket-weld-cross"):
            component.add_argument("--socket-bore-mm", type=float, help="Defaults to the socket bore tolerance midpoint")
            component.add_argument("--socket-depth-mm", type=float, help="Defaults to the minimum depth")
            component.add_argument("--socket-wall-mm", type=float, help="Defaults to the minimum average socket wall")
        if name == "socket-weld-coupling":
            component.add_argument("--form", choices=("full", "half"), default="full")
            component.add_argument("--body-bore-mm", type=float, help="Defaults to the fitting bore tolerance midpoint")
            component.add_argument("--laying-length-mm", type=float, help="Laying length E or F within the table tolerance")
        if name == "socket-weld-cap":
            component.add_argument("--end-wall-mm", type=float, help="Defaults to the minimum end wall")
        if name in ("socket-weld-elbow", "socket-weld-tee", "socket-weld-cross"):
            component.add_argument("--body-bore-mm", type=float, help="Defaults to the fitting bore tolerance midpoint")
            component.add_argument("--center-to-bottom-mm", type=float, help="Centre to socket shoulder within table tolerance")
        if name == "socket-weld-elbow":
            component.add_argument("--angle-deg", type=int, choices=(45, 90), required=True)
            component.add_argument("--bend-radius-mm", type=float, help="Optional circular bending radius within the available span")
        if name in ("malleable-threaded-elbow","malleable-threaded-junction"):
            component.add_argument("--bore-mode", choices=("minor","pitch","major"), default="pitch")
            component.add_argument("--body-bore-mm", type=float)
            component.add_argument("--wall-mm", type=float)
        if name == "malleable-threaded-elbow":
            component.add_argument("--angle-deg", type=int, choices=(45,90), required=True)
            component.add_argument("--bend-radius-mm", type=float)
        if name == "malleable-threaded-junction":
            component.add_argument("--form", choices=("tee","cross"), default="tee")
        if name == "malleable-threaded-coupling":
            component.add_argument("--reduced-size", help="Second and smaller NPS for a concentric reduction")
            component.add_argument("--length-mm", type=float)
            component.add_argument("--bore-mode", choices=("minor","pitch","major"), default="pitch")
        if name == "malleable-threaded-cap":
            component.add_argument("--top", choices=("rounded","flat"), default="rounded")
            component.add_argument("--interior", choices=("recessed","plain"), default="recessed")
            component.add_argument("--height-mm", type=float)
            component.add_argument("--bore-mode", choices=("minor","pitch","major"), default="pitch")
        if name == "square-pipe-plug":
            component.add_argument("--form", choices=("solid","cored"), default="solid")
            component.add_argument("--thread-envelope", choices=("minor","pitch","major"), default="major")
            component.add_argument("--length-mm", type=float)
            component.add_argument("--head-height-mm", type=float)
        if name == "lug-pipe-plug":
            component.add_argument("--form", choices=("square-lugs","slotted"), default="square-lugs")
            component.add_argument("--thread-envelope", choices=("minor","pitch","major"), default="major")
            component.add_argument("--length-mm", type=float)
            component.add_argument("--lug-height-mm", type=float)
            component.add_argument("--lug-gap-mm", type=float)
        if name == "countersunk-pipe-plug":
            component.add_argument("--drive", choices=("square","hex"))
            component.add_argument("--thread-envelope", choices=("minor","pitch","major"), default="major")
            component.add_argument("--length-mm", type=float)
            component.add_argument("--socket-depth-mm", type=float)
        if name == "reducing-pipe-bushing":
            component.add_argument("--head", choices=("hex","octagon"), default="hex")
            component.add_argument("--thread-envelope", choices=("minor","pitch","major"), default="pitch")
            component.add_argument("--external-thread-length-mm", type=float)
            component.add_argument("--internal-thread-length-mm", type=float)
            component.add_argument("--head-height-mm", type=float)
        if name == "pipe-locknut":
            component.add_argument("--material", choices=("malleable","ductile","cast-iron"), default="malleable")
            component.add_argument("--stock", choices=("cast","bar"), default="cast")
            component.add_argument("--head", choices=("hex","octagon"), default="hex")
            component.add_argument("--bore-mode", choices=("minor","pitch-min","pitch","pitch-max"), default="pitch")
            component.add_argument("--thickness-mm", type=float)
        if name in ("clt-panel", "lvl-panel"):
            component.add_argument("--length-mm", type=float, required=True, help="Panel dimension along X")
            component.add_argument("--width-mm", type=float, required=True, help="Panel dimension along Y")
            component.add_argument("--layered", action="store_true", help="Export each physical ply as a separate solid")
        if name == "welded-reinforcement-fabric":
            component.add_argument("--length-mm", type=float, help="Defaults to the stock sheet length")
            component.add_argument("--width-mm", type=float, help="Defaults to the stock sheet width")
            component.add_argument("--longitudinal-overhangs-mm", type=float, nargs=2, metavar=("X_START", "X_END"))
            component.add_argument("--transverse-overhangs-mm", type=float, nargs=2, metavar=("Y_START", "Y_END"))
        if name == "din-rail":
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--slot-pattern", help="Mounting slot length x width from the recipe")
            component.add_argument("--first-slot-center-mm", type=float, help="Defaults to a centred slot pattern")
        if name in ("drywall-stud", "drywall-track"):
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--thickness-mm", type=float, help="Defaults to the maximum stock sheet thickness")
        if name == "door-jamb-profile":
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--thickness-mm", type=float, help="Defaults to the nominal 2 mm sheet")
            component.add_argument("--first-slot-center-mm", type=float, help="Defaults to a centred slot pattern")
            component.add_argument("--unperforated", action="store_true", help="Generate the plain fit section")
        if name == "ceiling-cd-profile":
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--thickness-mm", type=float, help="Defaults to the maximum stock sheet thickness")
            component.add_argument("--lip-length-mm", type=float, help="Defaults to the drawing's 6 mm nominal")
        if name == "ceiling-ud-profile":
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--thickness-mm", type=float, help="Defaults to the maximum stock sheet thickness")
            component.add_argument("--flange-height-mm", type=float, help="Defaults to the midpoint of the documented range")
        if name == "die-spring":
            component.add_argument("--length-mm", type=float, required=True, help="Nominal ISO free length")
            component.add_argument("--installed-height-mm", type=float, help="Defaults to the free length")
            component.add_argument("--coil", type=float, nargs=4, metavar=("OD_MM", "WIRE_RADIAL_MM", "WIRE_AXIAL_MM", "TURNS"),
                                   help="Generate a rectangular-wire helix using supplied coil dimensions")
        if name == "drywall-hat-profile":
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--thickness-mm", type=float, help="Defaults to the 0.5 mm sheet that gives a 47 mm inside web")
            component.add_argument("--hem-length-mm", type=float, help="Defaults to the drawing's 3 mm nominal hem")
        if name == "timber-toothed-plate":
            component.add_argument("--nail-holes", action="store_true", help="Include the optional nail holes")
            component.add_argument("--tooth-layout", choices=("mixed", "parallel"),
                                   help="Choose the C8 mixed or all-parallel tooth fold lines")
            component.add_argument("--spike-alignment", choices=("aligned", "staggered"),
                                   help="Choose the relative alignment of the C10 spike patterns")
        if name in ("e-clip", "wire-snap-ring"):
            component.add_argument("--state", choices=("free", "seated"), default="free",
                                   help="Choose the free outline or the nominal seated assembly envelope")
        if name in LENGTH_COMMANDS:
            length = component.add_mutually_exclusive_group(required=True)
            length.add_argument("--length-mm", type=float)
            if name == "hex-bolt":
                length.add_argument("--length-in", type=float)
        if name == "anchor-rod":
            component.add_argument("--length-in", type=float, required=True,
                                   help="Overall straight rod length, under-head length or inside hook shank length")
            component.add_argument("--projection-thread-in", type=float, required=True)
            component.add_argument("--embedment-thread-in", type=float)
            component.add_argument("--hook-length-in", type=float, help="Inside length of a 90-degree hook")
            component.add_argument("--inside-bend-radius-in", type=float)
            component.add_argument("--grade", type=int, choices=(36, 55, 105))
            component.add_argument("--thread-class", choices=("1A", "2A"))
            component.add_argument("--head-form", choices=("hex", "heavy-hex"))
        if name in ("hv-assembly", "hr-assembly"):
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--grip-mm", type=float, required=True, help="Space between the two washers")
        if name in ("hr-countersunk-bolt", "hv-fit-bolt"):
            component.add_argument("--length-mm", type=float, required=True,
                                   help="Overall length for HR countersunk bolts, under-head length for HV fit bolts")
        if name == "hr-countersunk-bolt":
            component.add_argument("--grade", choices=("8.8", "10.9"), default="10.9")
        if name == "hrc-cup-head-bolt":
            component.add_argument("--length-mm", type=float, required=True, help="Nominal under-head bolt length")
            component.add_argument("--state", choices=("pre-installation", "installed"), default="pre-installation")
        if name == "rebar":
            component.add_argument("--length-mm", type=float, required=True)
            component.add_argument("--ribs", action="store_true", help="Include the selected CAD ribs")
            component.add_argument("--grade", choices=("B500A", "B500B", "B500C"))
        if name in ("u-rebar", "l-rebar"):
            component.add_argument("--leg-a-mm", type=float, required=True)
            component.add_argument("--inside-radius-mm", type=float, help="Defaults to the minimum scheduling radius")
        if name == "l-rebar":
            component.add_argument("--leg-b-mm", type=float, required=True)
        if name == "u-rebar":
            component.add_argument("--width-b-mm", type=float, required=True)
            component.add_argument("--leg-c-mm", type=float, required=True)
        if name == "solid-rivet":
            component.add_argument("--length-code", type=int, required=True, help="Length dash number, 1/16 in units")
        if name == "aircraft-screw":
            component.add_argument("--length-code", type=int, required=True, help="Length dash number from the drawing")
            component.add_argument("--material-code", help="Drawing material code. See the recipe list for options.")
        if name in ("blind-rivet", "aircraft-bolt"):
            component.add_argument("--grip-code", type=int, required=True, help="Grip dash number from the series")
        component.add_argument("--sculta-ifc", default="sculta-ifc", help="Exporter executable")
        component.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        dimensions = json.loads(args.dimensions.read_text(encoding="utf-8"))
        if args.command == "list":
            result = {
                "standard": dimensions["standard"],
                "sizes": {
                    size: {key: row[key] for key in ("lengths_mm", "lengths_in", "length_codes", "grip_sizes",
                                                   "partial_thread_lengths_mm", "grip_ranges_mm",
                                                   "length_sizes", "length_range_mm", "custom_length_mm", "head_diameters_mm",
                                                   "grades", "thread_classes", "datum_diameters_mm", "min_face_margin_mm",
                                                   "minimum_effective_diameter_mm", "minimum_length_exclusive_mm",
                                                   "maximum_length_mm", "bolt_holes", "alternate_bolt_holes", "bore_mm",
                                                   "center_to_end_mm", "center_to_center_mm", "back_to_face_mm",
                                                   "run_center_to_end_mm", "outlet_center_to_end_mm",
                                                   "outlet_length_recommended_only", "end_to_end_mm", "wall_limit_mm",
                                                   "length_at_or_below_limit_mm", "length_above_limit_mm")
                           if key in row}
                    for size, row in dimensions["sizes"].items()
                },
            }
            if dimensions["standard"] == WIRE_ROPE_THIMBLE_STANDARD:
                result["rope_diameter_range_mm"] = dimensions["rope_diameter_range_mm"]
            if dimensions["standard"] == SOLID_THIMBLE_STANDARD:
                result["size_parameter"] = "Nominal rope diameter in mm"
                result["outside_width_to_rope_diameter_range"] = dimensions["outside_width_to_rope_diameter_range"]
                result["outside_length_to_width_range"] = dimensions["outside_length_to_width_range"]
            if dimensions["standard"] in (OVAL_WIRE_ROPE_FERRULE_STANDARD,WIRE_ROPE_GRIP_DESIGN_1_STANDARD,
                                          STANDARD_TUBE_CLAMP_BODY_STANDARD,HEAVY_TUBE_CLAMP_BODY_STANDARD,
                                          TWIN_TUBE_CLAMP_BODY_STANDARD,WORM_HOSE_CLAMP_STANDARD):
                result["sizes"] = dimensions["sizes"]
            if dimensions["standard"] in (MALLEABLE_THREADED_ELBOW_STANDARD,SQUARE_PIPE_PLUG_STANDARD,
                                          LUG_PIPE_PLUG_STANDARD,COUNTERSUNK_PIPE_PLUG_STANDARD,REDUCING_PIPE_BUSHING_STANDARD,
                                          PIPE_LOCKNUT_STANDARD):
                result["sizes"] = dimensions["sizes"]
            if dimensions["standard"] in KEY_LOCKED_INSERT_DRAWINGS:
                prefix = dimensions["standard"][:-1]
                result["sizes"] = {
                    f"{prefix}{material}{dash}{lock}": {
                        "internal_thread": row["internal_thread"], "external_thread": row["external_thread"],
                    }
                    for dash, row in dimensions["sizes"].items()
                    for material in KEY_LOCKED_INSERT_MATERIALS
                    for lock in KEY_LOCKED_INSERT_LOCKS
                }
            if dimensions["standard"] == UNHARDENED_PIN_STANDARD:
                result.update(fits=list(dimensions["fits"]), materials=list(dimensions["materials"]))
            if dimensions["standard"] in (AIRCRAFT_SCREW_DRAWING, FLUSH_AIRCRAFT_SCREW_DRAWING) and "materials" in dimensions:
                result["material_codes"] = dimensions["materials"]
            if dimensions["standard"] == LVL_STANDARD:
                result.update(
                    normal_minimum_length_mm=dimensions["normal_minimum_length_mm"],
                    maximum_length_mm=dimensions["maximum_length_mm"],
                )
            if dimensions["standard"] == CLT_PANEL_SERIES:
                result.update(maximum_length_mm=dimensions["maximum_length_mm"],
                              maximum_width_mm=dimensions["maximum_width_mm"], sizes={
                                  size: {field: row[field] for field in ("thickness_mm", "panel_type", "construction", "plies")}
                                  for size, row in dimensions["sizes"].items()
                              })
            if dimensions["standard"] == LVL_PANEL_SERIES:
                result.update(
                    maximum_width_mm=dimensions["maximum_width_mm"],
                    maximum_length_mm=dimensions["maximum_length_mm"],
                    maximum_wide_length_mm=dimensions["maximum_wide_length_mm"],
                    wide_length_threshold_mm=dimensions["wide_length_threshold_mm"],
                    sizes={
                        size: {field: row[field] for field in ("thickness_mm", "layup", "common_widths_mm", "certificate_widths_mm")}
                        for size, row in dimensions["sizes"].items()
                    },
                )
            if dimensions["standard"] == WELDED_FABRIC_SERIES:
                result.update(stock_length_mm=dimensions["stock_length_mm"], stock_width_mm=dimensions["stock_width_mm"],
                              sizes={
                                  size: {field: row[field] for field in ("longitudinal_diameter_mm", "longitudinal_pitch_mm",
                                                                         "transverse_diameter_mm", "transverse_pitch_mm")}
                                  for size, row in dimensions["sizes"].items()
                              })
            if dimensions["standard"] in (DIN_RAIL_SERIES, IEC_TOP_HAT_RAIL_SERIES, G_SECTION_RAIL_SERIES):
                result.update(
                    maximum_stock_length_mm=dimensions["maximum_stock_length_mm"],
                    sizes={size: {name: row[name] for name in ("width_mm", "height_mm", "wall_mm", "slots")}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] == C_SECTION_RAIL_SERIES:
                result.update(
                    maximum_cut_length_mm=dimensions["maximum_cut_length_mm"],
                    sizes={size: {name: row[name] for name in
                                  ("width_mm", "height_mm", "wall_mm", "opening_mm", "return_depth_mm")}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] in (DRYWALL_STUD_SERIES, DRYWALL_TRACK_SERIES):
                fields = ["width_mm", "left_flange_mm", "right_flange_mm", "stock_lengths_mm"]
                if dimensions["standard"] == DRYWALL_STUD_SERIES:
                    fields.append("lip_mm")
                result.update(
                    thickness_range_mm=dimensions["thickness_range_mm"],
                    sizes={size: {name: row[name] for name in fields}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] == DOOR_JAMB_SERIES:
                result.update(
                    thickness_range_mm=dimensions["thickness_range_mm"], slot=dimensions["slot"],
                    sizes={size: {name: row[name] for name in ("width_mm", "flange_mm", "slot_rows_x_mm", "stock_lengths_mm")}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] == CD_CEILING_SERIES:
                result.update(
                    thickness_range_mm=dimensions["thickness_range_mm"],
                    sizes={size: {name: row[name] for name in ("width_mm", "height_mm", "lip_length_range_mm", "stock_lengths_mm")}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] == UD_CEILING_SERIES:
                result.update(
                    thickness_range_mm=dimensions["thickness_range_mm"],
                    sizes={size: {name: row[name] for name in ("width_mm", "flange_height_range_mm", "stock_lengths_mm")}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] == DRYWALL_HAT_SERIES:
                result.update(
                    thickness_range_mm=dimensions["thickness_range_mm"],
                    sizes={size: {name: row[name] for name in
                                  ("width_mm", "body_width_mm", "height_mm", "hem_nominal_mm", "hem_tolerance_mm", "stock_lengths_mm")}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] in DIE_SPRING_STANDARDS:
                result.update(
                    rate_class=dimensions["rate_class"], color=dimensions["color"],
                    sizes={size: {name: row[name] for name in
                                  ("hole_diameter_mm", "rod_diameter_mm", "rates_by_free_length_mm")}
                           for size, row in dimensions["sizes"].items()},
                )
            if dimensions["standard"] == WELDING_NECK_FLANGE_STANDARD:
                result["sizes"] = {
                    size: {name: row[name] for name in
                           ("bore_mm", "weld_end_diameter_mm", "bolt_hole_count", "dimensions_class")}
                          | {"ring_joint": row.get("ring_joint", {}).get("ring")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == SLIP_ON_FLANGE_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("minimum_slip_on_bore_mm", "slip_on_bore_positive_tolerance_mm",
                                                          "ring_joint")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == SOCKET_WELD_FLANGE_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("through_bore_mm", "socket_diameter_mm", "socket_depth_mm",
                                                          "ring_joint")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == LAPPED_JOINT_FLANGE_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("minimum_lapped_bore_mm", "lapped_bore_positive_tolerance_mm",
                                                          "bore_corner_radius_mm")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == LAP_JOINT_STUB_END_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("length_by_pattern_mm", "barrel_outside_diameter_range_mm",
                                                          "lap_outside_diameter_mm", "fillet_radius_mm")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == OPEN_TIMING_BELT_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("pitch_mm", "widths_mm",
                           "single_sided_height_options_mm", "double_sided_height_mm")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == PROFILE_G_BELT_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("pitch_mm", "width_tolerances_mm", "tooth_height_mm")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == PROFILE_G_PULLEY_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("pitch_mm", "groove_ranges", "minimum_face_widths_mm",
                                                          "listed_outside_diameters_mm")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == PROFILE_H_BELT_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("pitch_mm", "width_tolerances_mm", "whole_height_mm")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == IMPERIAL_TIMING_BELT_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("pitch_mm", "widths", "listed_length_tolerances_mm")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == IMPERIAL_TIMING_PULLEY_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in ("pitch_mm", "minimum_teeth", "minimum_face_widths_mm",
                                                          "groove_floor_radius_maximum_mm", "involute_racks") if field in row}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] in (SPUR_GEAR_STANDARD,STRAIGHT_GEAR_RACK_STANDARD):
                result["modules_mm"] = dimensions["modules_mm"]
                result["discouraged_modules_mm"] = dimensions["discouraged_modules_mm"]
                radius_field = ("tool_tip_radius_coefficient" if dimensions["standard"] == SPUR_GEAR_STANDARD
                                else "rack_root_radius_coefficient")
                result["sizes"] = {
                    size: {field: row[field] for field in ("pressure_angle_deg","addendum_coefficient",
                                                          "dedendum_coefficient",radius_field)}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] in (CASTOR_PLATE_STANDARD,HIGHER_SPEED_CASTOR_PLATE_STANDARD):
                result["sizes"] = {
                    size: {field: row[field] for field in ("outer_dimensions_mm","bolt_pitch_mm","fixing_bolt_diameters_mm",
                                                          "slotted_minimum_span_mm","compatible_wheel_diameters_mm")}
                    for size,row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == CASTOR_STEM_STANDARD:
                result["sizes"] = {size: row["stem_diameters_mm"] for size,row in dimensions["sizes"].items()}
            if dimensions["standard"] == CASTOR_WHEEL_STANDARD:
                result["sizes"] = {size: row["hub_width_and_axle_mm"] for size,row in dimensions["sizes"].items()}
            if dimensions["standard"] == TYPE_R_GASKET_STANDARD:
                result["sizes"] = {
                    size: {field: row[field] for field in
                           ("pitch_diameter_mm", "octagonal_height_mm", "oval_height_mm", "b16_5_welding_neck_designations")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] in (TYPE_RX_GASKET_STANDARD, TYPE_BX_GASKET_STANDARD):
                result["sizes"] = {
                    size: {field: row[field] for field in
                           ("outside_diameter_mm", "height_mm", "pressure_passage_diameter_mm")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] in SPIRAL_WOUND_GASKET_STANDARDS:
                result["sizes"] = {
                    size: {field: row[field] for field in
                           ("winding_inside_diameter_mm", "winding_outside_diameter_mm",
                            "centering_ring_outside_diameter_mm", "inner_ring_inside_diameter_mm",
                            "inner_ring_required_by_class")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] in GROOVED_METAL_GASKET_STANDARDS:
                result["sizes"] = {
                    size: {field: row[field] for field in
                           ("core_inside_diameter_mm", "core_outside_diameter_mm", "centering_outside_diameter_mm")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == SOCKET_WELD_COUPLING_STANDARD:
                result["sizes"] = {
                    size: {name: row[name] for name in
                           ("socket_bore_range_mm", "body_bore_range_mm", "socket_depth_min_mm",
                            "socket_wall_average_min_mm", "laying_lengths_mm")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == SOCKET_WELD_CAP_STANDARD:
                result["sizes"] = {
                    size: {name: row[name] for name in
                           ("socket_bore_range_mm", "socket_depth_min_mm", "socket_wall_average_min_mm", "end_wall_min_mm")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] in (SOCKET_WELD_ELBOW_STANDARD, SOCKET_WELD_TEE_STANDARD, SOCKET_WELD_CROSS_STANDARD):
                result["sizes"] = {
                    size: {name: row[name] for name in
                           ("socket_bore_range_mm", "body_bore_range_mm", "body_wall_min_mm", "socket_depth_min_mm",
                            "socket_wall_average_min_mm", "center_to_bottom_mm", "center_to_bottom_tolerance_mm")}
                    for size, row in dimensions["sizes"].items()
                }
            if dimensions["standard"] == FLAT_GASKET_SERIES:
                result["materials"] = dimensions["materials"]
            if dimensions["standard"] == UNHARDENED_TAPPED_PIN_STANDARD:
                result["materials"] = list(dimensions["materials"])
            if dimensions["standard"] in (SLOTTED_PIN_STANDARD, LIGHT_SLOTTED_PIN_STANDARD) and "materials" in dimensions:
                result.update(materials=list(dimensions["materials"]), single_chamfer_min_diameter_mm=10)
            if dimensions["standard"] in COILED_PIN_STANDARDS and "materials" in dimensions:
                result["materials"] = list(dimensions["materials"])
            if dimensions["standard"] == DOWEL_PIN_STANDARD and "material_forms" in dimensions:
                result["material_forms"] = list(dimensions["material_forms"])
            if dimensions["standard"] == TAPER_PIN_STANDARD and "pin_types" in dimensions:
                result["pin_types"] = list(dimensions["pin_types"])
            if dimensions["standard"] == ANCHOR_ROD_STANDARD and "heads" in dimensions:
                result["head_forms_by_diameter_in"] = {
                    diameter: list(forms) for diameter, forms in dimensions["heads"].items()
                }
            if dimensions["standard"] == LOCKING_HELICAL_INSERT_DRAWING:
                result["sizes"] = {
                    f"{base}{suffix}": {"thread": row["thread"], "nominal_length_in": row["nominal_length_in"]}
                    for base, row in dimensions["sizes"].items()
                    for suffix in LOCKING_HELICAL_FINISHES
                }
        else:
            standard = dimensions["standard"]
            obj_mesh = None
            if standard not in standards[args.command]:
                raise ValueError(f"{args.command} requires {' or '.join(standards[args.command])}")
            if args.command == "anchor-rod":
                embedded = (0 if args.embedment_thread_in is None else
                            positive_number(args.embedment_thread_in, "Embedded thread length (in)"))
                script, result = anchor_rod(
                    dimensions, args.size,
                    positive_number(args.length_in, "Rod length (in)"),
                    positive_number(args.projection_thread_in, "Projected thread length (in)"),
                    embedded,
                    hook_length=args.hook_length_in, inside_bend_radius=args.inside_bend_radius_in,
                    grade=args.grade, thread_class=args.thread_class, head_form=args.head_form,
                )
            elif args.command in ("hv-assembly", "hr-assembly"):
                script, result = structural_bolt_assembly(
                    dimensions, args.size,
                    positive_mm(args.length_mm, "Bolt length"),
                    positive_mm(args.grip_mm, "Grip between washers"),
                    standard,
                )
            elif args.command == "hr-countersunk-bolt":
                script, result = hr_countersunk_bolt(dimensions, args.size,
                                                     positive_mm(args.length_mm, "Overall bolt length"), args.grade)
            elif args.command == "hv-fit-bolt":
                script, result = hv_fit_bolt(dimensions, args.size,
                                            positive_mm(args.length_mm, "Under-head bolt length"))
            elif args.command == "hrc-cup-head-bolt":
                script, result = hrc_cup_head_bolt(dimensions, args.size,
                                                 positive_mm(args.length_mm, "Under-head bolt length"), args.state)
            elif args.command == "rebar":
                script, result = rebar(dimensions, args.size,
                                       positive_mm(args.length_mm, "Bar length"), args.ribs, grade=args.grade)
            elif args.command == "u-rebar":
                script, result = u_rebar(dimensions, args.size, positive_mm(args.leg_a_mm, "Leg A"),
                                         positive_mm(args.width_b_mm, "Width B"), positive_mm(args.leg_c_mm, "Leg C"),
                                         standard, inside_radius=args.inside_radius_mm)
            elif args.command == "l-rebar":
                script, result = right_angle_rebar(
                    dimensions, args.size, positive_mm(args.leg_a_mm, "Leg A"),
                    positive_mm(args.leg_b_mm, "Leg B"), standard, inside_radius=args.inside_radius_mm,
                )
            elif args.command == "solid-rivet":
                script, result = solid_rivet(dimensions, args.size, args.length_code, standard)
            elif args.command in ("open-blind-rivet", "closed-blind-rivet"):
                script, result = metric_blind_rivet(dimensions, args.size, positive_mm(args.length_mm, "Length"),
                                                   mandrel_projection=args.mandrel_projection_mm, standard=standard)
            elif args.command == "blind-rivet":
                script, result = blind_rivet(dimensions, args.size, args.grip_code, standard)
            elif args.command == "aircraft-bolt":
                script, result = aircraft_bolt(dimensions, args.size, args.grip_code, standard)
            elif args.command == "aircraft-screw":
                script, result = aircraft_screw(dimensions, args.size, args.length_code, standard, args.material_code)
            elif args.command == "beveled-washer":
                script, result = beveled_washer(dimensions, args.size, standard,
                                                transverse_width=args.transverse_width_mm)
            elif args.command == "direct-tension-indicator":
                script, result = direct_tension_indicator(
                    dimensions, args.size, standard, args.property_designation,
                    args.protrusion_count, args.protrusion_height_mm,
                )
            elif args.command == "dti-face-washer":
                script, result = dti_face_washer(dimensions, args.size, standard)
            elif args.command == "o-ring":
                script, result = o_ring(dimensions, args.size, standard)
            elif args.command == "radial-shaft-seal":
                script, result = radial_shaft_seal(dimensions, args.size, args.design, args.compound)
            elif args.command == "roller-chain":
                script, result = roller_chain(dimensions, args.size, args.links, args.start_link)
            elif args.command == "roller-chain-sprocket":
                obj_mesh, result = roller_chain_sprocket(dimensions, args.size, args.teeth,
                                                        args.bore_mm, args.tip_diameter_mm)
                script = None
            elif args.command == "v-belt-pulley":
                script, result = v_belt_pulley(dimensions, args.size, args.datum_diameter_mm,
                                               args.grooves, args.bore_mm, args.face_margin_mm)
            elif args.command == "v-ribbed-pulley":
                script, result = v_ribbed_pulley(dimensions, args.size, args.effective_diameter_mm,
                                                 args.grooves, args.bore_mm, args.face_margin_mm)
            elif args.command == "v-ribbed-belt":
                script, obj_mesh, result = v_ribbed_belt(dimensions, args.size, args.effective_length_mm,
                                                       args.ribs, args.mounted_diameter_mm)
            elif args.command == "open-timing-belt":
                script, result = open_timing_belt(dimensions, args.size, args.width_mm, args.length_mm,
                                                  args.teeth, args.layout, args.height_mm)
            elif args.command == "profile-g-belt":
                script, result = profile_g_belt(dimensions, args.size, args.teeth, args.width_mm)
            elif args.command == "profile-g-pulley":
                script, result = profile_g_pulley(dimensions, args.size, args.teeth, args.width_mm, args.bore_mm,
                                                   args.face_width_mm, args.flanges, args.guide_flange_mm)
            elif args.command == "profile-h-belt":
                script, result = profile_h_belt(dimensions, args.size, args.teeth, args.width_mm)
            elif args.command == "imperial-timing-belt":
                script, result = imperial_timing_belt(dimensions, args.size, args.teeth, args.width_mm, args.layout)
            elif args.command == "imperial-timing-pulley":
                script, result = imperial_timing_pulley(dimensions, args.size, args.teeth, args.width_mm, args.bore_mm,
                                                         args.face_width_mm, args.flanges, args.guide_flange_mm,
                                                         args.floor_radius_mm,args.groove)
            elif args.command == "spur-gear":
                script, result = spur_gear(dimensions, args.size, args.module_mm,args.teeth,args.face_width_mm,
                                           args.bore_mm,args.profile_shift,args.tooth_thinning_mm)
            elif args.command == "straight-gear-rack":
                script, result = straight_gear_rack(dimensions, args.size, args.module_mm,args.face_width_mm,
                                                     args.backing_mm,args.length_mm,args.teeth,args.tooth_phase,
                                                     args.tooth_thinning_mm)
            elif args.command == "castor-top-plate":
                script, result = castor_top_plate(dimensions, args.size, args.thickness_mm,args.bolt_mm,args.wheel_mm,
                                                  args.slot_span_mm,args.corner_radius_mm)
            elif args.command == "castor-solid-stem":
                script, result = castor_solid_stem(dimensions, args.size,args.stem_mm,args.actual_mm,args.length_mm,
                                                   args.collar_mm,args.cross_hole,args.hole_mm,args.hole_centre_mm)
            elif args.command == "industrial-castor-wheel":
                script, result = industrial_castor_wheel(dimensions, args.size,args.hub_width_mm,args.axle_mm,
                                                         args.actual_diameter_mm,args.actual_hub_width_mm,args.tread_width_mm,
                                                         args.tread_depth_mm,args.hub_diameter_mm,args.shoulder_radius_mm)
            elif args.command == "industrial-castor":
                wheels = json.loads(args.wheel_dimensions.read_text(encoding="utf-8"))
                script, obj_mesh, result = industrial_castor(
                    dimensions,wheels,args.size,f"{args.wheel_mm:g}",mode=args.mode,bolt=args.bolt_mm,hub_width=args.hub_width_mm,
                    axle=args.axle_mm,plate_thickness=args.plate_thickness_mm,fork_thickness=args.fork_thickness_mm,
                    clearance=args.running_clearance_mm,slot_span=args.slot_span_mm,corner_radius=args.corner_radius_mm,
                    mount_height=args.overall_height_mm,offset=args.offset_mm,swivel_height=args.swivel_height_mm,yaw=args.swivel_angle_deg,
                )
            elif args.command in ("plate-flange", "blind-flange"):
                script, result = pipe_flange(dimensions, args.size, args.facing, getattr(args, "bore_mm", None),
                                             args.bolt_holes, standard=standard)
            elif args.command == "welding-neck-flange":
                script, obj_mesh, result = welding_neck_flange(dimensions, args.size, args.bore_mm,
                                                               args.weld_end, args.facing)
            elif args.command == "slip-on-flange":
                script, obj_mesh, result = slip_on_flange(dimensions, args.size, args.bore_mm,
                                                          args.hub_taper_deg,args.facing)
            elif args.command == "socket-welding-flange":
                script, obj_mesh, result = socket_welding_flange(dimensions, args.size, args.bore_mm, args.socket_mm,
                                                                 args.hub_taper_deg,args.facing)
            elif args.command == "lapped-joint-flange":
                script, obj_mesh, result = lapped_joint_flange(dimensions, args.size, args.bore_mm,args.hub_taper_deg)
            elif args.command == "flat-gasket":
                script, result = flat_gasket(dimensions, args.size, args.thickness_mm, args.material)
            elif args.command == "ring-joint-gasket":
                if standard in (TYPE_RX_GASKET_STANDARD, TYPE_BX_GASKET_STANDARD):
                    script, obj_mesh, result = pressure_ring_joint_gasket(dimensions, args.size,
                                                                          args.section, args.corner_radius_fraction)
                else:
                    if args.corner_radius_fraction is not None:
                        raise ValueError("Type R uses the tabulated corner radius")
                    script, result = ring_joint_gasket(dimensions, args.size, args.section)
            elif args.command == "spiral-wound-gasket":
                script, result = spiral_wound_gasket(dimensions, args.size, args.filler, args.inner_ring,
                                                                     args.winding_thickness_mm, args.ring_thickness_mm)
            elif args.command == "grooved-metal-gasket":
                script, result = grooved_metal_gasket(
                    dimensions, args.size, args.covering, core_thickness=args.core_thickness_mm,
                    covering_thickness=args.covering_thickness_mm, centering_thickness=args.centering_thickness_mm,
                    pitch=args.groove_pitch_mm, depth=args.groove_depth_mm,
                )
            elif args.command == "butt-weld-elbow":
                obj_mesh, result = butt_weld_elbow(dimensions, args.size, args.angle_deg, args.wall_mm)
                script = None
            elif args.command == "butt-weld-return":
                obj_mesh, result = butt_weld_return(dimensions, args.size, args.wall_mm)
                script = None
            elif args.command in ("butt-weld-tee", "butt-weld-cross"):
                script, result = butt_weld_junction(dimensions, args.size, args.wall_mm,
                                                    getattr(args, "outlet_mm", None),
                                                    getattr(args, "outlet_wall_mm", None))
            elif args.command == "butt-weld-reducer":
                script, obj_mesh, result = butt_weld_reducer(dimensions, args.size, args.wall_mm,
                                                            args.small_wall_mm, args.alignment)
            elif args.command == "butt-weld-cap":
                script, result = butt_weld_cap(dimensions, args.size, args.wall_mm, args.length_mm)
            elif args.command == "lap-joint-stub-end":
                script, result = lap_joint_stub_end(dimensions, args.size, args.pattern,args.wall_mm,args.length_mm,
                                                    args.lap_thickness_mm,args.lap_diameter_mm,args.fillet_radius_mm,args.weld_end)
            elif args.command == "socket-weld-coupling":
                script, result = socket_weld_coupling(
                    dimensions, args.size, args.form, args.socket_bore_mm, args.body_bore_mm,
                    args.socket_depth_mm, args.socket_wall_mm, args.laying_length_mm,
                )
            elif args.command == "socket-weld-cap":
                script, result = socket_weld_cap(
                    dimensions, args.size, args.socket_bore_mm, args.socket_depth_mm, args.socket_wall_mm, args.end_wall_mm,
                )
            elif args.command == "socket-weld-elbow":
                script, obj_mesh, result = socket_weld_elbow(
                    dimensions, args.size, args.angle_deg, args.socket_bore_mm, args.body_bore_mm, args.socket_depth_mm,
                    args.socket_wall_mm, args.center_to_bottom_mm, args.bend_radius_mm,
                )
            elif args.command == "malleable-threaded-elbow":
                script, obj_mesh, result = malleable_threaded_elbow(
                    dimensions,args.size,args.angle_deg,args.bore_mode,args.body_bore_mm,args.wall_mm,args.bend_radius_mm,
                )
            elif args.command == "malleable-threaded-junction":
                script, result = malleable_threaded_junction(
                    dimensions,args.size,args.form,args.bore_mode,args.body_bore_mm,args.wall_mm,
                )
            elif args.command == "malleable-threaded-coupling":
                script, obj_mesh, result = malleable_threaded_coupling(
                    dimensions,args.size,args.reduced_size,args.length_mm,args.bore_mode,
                )
            elif args.command == "malleable-threaded-cap":
                script, result = malleable_threaded_cap(
                    dimensions,args.size,args.top,args.interior,args.height_mm,args.bore_mode,
                )
            elif args.command == "square-pipe-plug":
                script, result = square_pipe_plug(
                    dimensions,args.size,args.form,args.thread_envelope,args.length_mm,args.head_height_mm,
                )
            elif args.command == "lug-pipe-plug":
                script, result = lug_pipe_plug(
                    dimensions,args.size,args.form,args.thread_envelope,args.length_mm,args.lug_height_mm,args.lug_gap_mm,
                )
            elif args.command == "countersunk-pipe-plug":
                script, result = countersunk_pipe_plug(
                    dimensions,args.size,args.drive,args.thread_envelope,args.length_mm,args.socket_depth_mm,
                )
            elif args.command == "reducing-pipe-bushing":
                script, result = reducing_pipe_bushing(
                    dimensions,args.size,args.head,args.thread_envelope,args.external_thread_length_mm,
                    args.internal_thread_length_mm,args.head_height_mm,
                )
            elif args.command == "pipe-locknut":
                script, result = pipe_locknut(
                    dimensions,args.size,args.material,args.stock,args.head,args.bore_mode,args.thickness_mm,
                )
            elif args.command in ("socket-weld-tee", "socket-weld-cross"):
                script, result = socket_weld_junction(
                    dimensions, args.size, standard, args.socket_bore_mm, args.body_bore_mm, args.socket_depth_mm,
                    args.socket_wall_mm, args.center_to_bottom_mm,
                )
            elif args.command == "clt-panel":
                script, result = clt_panel(dimensions, args.size, args.length_mm, args.width_mm, args.layered)
            elif args.command == "lvl-panel":
                script, result = lvl_panel(dimensions, args.size, args.length_mm, args.width_mm, args.layered)
            elif args.command == "welded-reinforcement-fabric":
                script, result = welded_fabric(dimensions, args.size, args.length_mm, args.width_mm,
                                               args.longitudinal_overhangs_mm, args.transverse_overhangs_mm)
            elif args.command == "din-rail":
                script, result = din_rail(dimensions, args.size, args.length_mm,
                                          args.slot_pattern, args.first_slot_center_mm)
            elif args.command in ("drywall-stud", "drywall-track"):
                script, result = drywall_profile(dimensions, args.size, args.length_mm, args.thickness_mm, standard)
            elif args.command == "door-jamb-profile":
                script, result = door_jamb_profile(dimensions, args.size, args.length_mm, args.thickness_mm,
                                                    args.first_slot_center_mm, args.unperforated)
            elif args.command == "ceiling-cd-profile":
                script, result = ceiling_cd_profile(dimensions, args.size, args.length_mm, args.thickness_mm,
                                                    args.lip_length_mm)
            elif args.command == "ceiling-ud-profile":
                script, result = ceiling_ud_profile(dimensions, args.size, args.length_mm, args.thickness_mm,
                                                    args.flange_height_mm)
            elif args.command == "drywall-hat-profile":
                script, result = drywall_hat_profile(dimensions, args.size, args.length_mm, args.thickness_mm,
                                                     args.hem_length_mm)
            elif args.command == "die-spring":
                script, obj_mesh, result = die_spring(dimensions, args.size, args.length_mm, args.installed_height_mm, args.coil)
            elif args.command == "floating-nutplate":
                script, result = floating_nutplate(dimensions, args.size, standard, args.float_x_in, args.float_y_in)
            elif args.command == "spherical-plain-bearing":
                script, result = spherical_plain_bearing(dimensions, args.size, standard, args.tilt_deg)
            elif args.command == "rod-end":
                script, result = rod_end(dimensions, args.size, standard, args.tilt_deg)
            elif args.command == "shaft-collar":
                script, result = shaft_collar(dimensions, args.size, standard, args.tip_clearance_mm)
            elif args.command == "clamp-collar":
                script, result = clamp_collar(dimensions, args.size, standard)
            elif args.command == "disc-spring":
                script, result = disc_spring(dimensions, args.size, standard, args.deflection_mm)
            elif args.command == "bearing-locknut":
                script, result = bearing_locknut(dimensions, args.size, standard)
            elif args.command == "bearing-locking-clip":
                script, result = bearing_locking_clip(dimensions, args.size, standard)
            elif args.command == "e-clip":
                script, result = e_clip(dimensions, args.size, standard, args.state)
            elif args.command == "wire-snap-ring":
                script, result = wire_snap_ring(dimensions, args.size, standard, args.state)
            elif args.command == "timber-ring-connector":
                script, result = timber_ring_connector(dimensions, args.size, standard)
            elif args.command == "timber-shear-plate":
                script, result = timber_shear_plate(dimensions, args.size, standard)
            elif args.command == "timber-block-connector":
                script, result = timber_block_connector(dimensions, args.size, standard)
            elif args.command == "timber-toothed-plate":
                script, result = timber_toothed_plate(dimensions, args.size, standard, args.nail_holes,
                                                      args.tooth_layout, args.spike_alignment)
            elif args.command == "bearing-lockwasher":
                script, result = bearing_lockwasher(dimensions, args.size, standard)
            elif args.command == "headless-clevis-pin":
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               hole_spacing=args.hole_spacing_mm, split_hole=args.split_hole_mm)
            elif args.command == "clevis-pin":
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               hole_axis=args.hole_axis_mm, split_hole=args.split_hole_mm)
            elif args.command == "unhardened-parallel-pin":
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               fit=args.fit, material_code=args.material)
            elif args.command == "unhardened-tapped-dowel-pin":
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               material_code=args.material)
            elif args.command in ("slotted-spring-pin", "light-slotted-spring-pin"):
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               material_code=args.material, chamfer_ends=args.chamfer_ends)
            elif args.command == "coiled-spring-pin":
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               material_code=args.material)
            elif args.command == "parallel-dowel-pin":
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               material_form=args.material_form)
            elif args.command == "taper-pin":
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                               pin_type=args.pin_type)
            elif args.command == "steel-bar":
                script, result = steel_bar(dimensions, args.size, positive_mm(args.length_mm, "Length"), standard,
                                           corner_radius=args.corner_radius_mm)
            elif args.command == "cylindrical-roller":
                script, result = bearing_roller(dimensions, args.size, positive_mm(args.length_mm, "Length"),
                                                 standard, corner_radius=args.corner_radius_mm)
            elif args.command in ("round-head-grooved-pin", "countersunk-head-grooved-pin"):
                script, result = pin_component(dimensions, args.size, positive_mm(args.length_mm, "Length"),
                                               standard, point_form=args.point_form)
            elif args.command == "nail":
                script, result = nail(dimensions, args.size, positive_mm(args.length_mm, "Length"),
                                      standard, head_diameter=args.head_diameter_mm)
            elif args.command == "shear-stud":
                script, result = shear_stud(dimensions, args.size, positive_mm(args.length_mm, "Length"),
                                            standard, head_diameter=args.head_diameter_mm)
            elif args.command == "lifting-eye-bolt":
                script, obj_mesh, result = lifting_eye_bolt(dimensions,args.size,args.shank_length_mm,
                                                            args.relief_length_mm,args.relief_diameter_mm)
            elif args.command == "lifting-eye-nut":
                script, obj_mesh, result = lifting_eye_nut(dimensions,args.size,args.bore_mode)
            elif args.command == "forged-eye-bolt":
                script, result = forged_eye_bolt(dimensions,args.size,args.eye_opening_mm,args.eye_section_mm,
                                                args.collar_diameter_mm,args.collar_thickness_mm,args.runout_radius_mm)
            elif args.command in ("dee-shackle","bow-shackle"):
                script, obj_mesh, result = shackle(dimensions,args.size,args.body_diameter_mm,args.pin_diameter_mm,
                                                  args.eye_gap_mm,args.eye_diameter_mm,args.inside_length_mm,
                                                  args.clearance_bore_mm,body_form=args.command.split("-")[0],
                                                  bow_radius=getattr(args,"bow_radius_mm",None),pin_type=args.pin_type)
            elif args.command == "open-turnbuckle-body":
                script, result = open_turnbuckle_body(dimensions,args.size,args.length_mm,args.end_diameter_mm,
                                                       args.frame_width_mm,args.window_width_mm,args.rail_depth_mm,
                                                       args.thread_depth_mm,args.end_length_mm,args.bore_mode)
            elif args.command == "closed-turnbuckle-body":
                script, result = closed_turnbuckle_body(dimensions,args.size,args.length_mm,args.outer_diameter_mm,
                                                         args.wall_thickness_mm,args.end_diameter_mm,args.thread_depth_mm,
                                                         args.inspection_offset_mm,args.wrench_hole_mm,
                                                         args.inspection_hole_mm,args.bore_mode)
            elif args.command == "hex-turnbuckle-body":
                script, result = hex_turnbuckle_body(dimensions,args.size,args.length_mm,args.across_flats_mm,
                                                      args.thread_depth_mm,args.relief_diameter_mm,args.inspection_offset_mm,
                                                      args.inspection_hole_mm,args.bore_mode)
            elif args.command == "turnbuckle-weld-stud":
                script, obj_mesh, result = turnbuckle_weld_stud(dimensions,args.size,args.length_mm,args.thread_length_mm,
                                                               args.runout_mm,args.hand,args.thread_geometry)
            elif args.command == "partially-threaded-arc-stud":
                script, result = partially_threaded_arc_stud(dimensions,args.size,args.length_mm,args.state,args.neck_diameter_mm,
                                                              args.tip_angle_deg,args.stock_length_mm,args.collar_diameter_mm,
                                                              args.collar_height_mm,args.thread_length_mm)
            elif args.command in ("fully-threaded-arc-stud","virtually-threaded-arc-stud"):
                script, result = fully_threaded_arc_stud(dimensions,args.size,args.length_mm,args.state,args.tip_angle_deg,
                                                          args.stock_length_mm,args.collar_diameter_mm,args.collar_height_mm,
                                                          args.agreed_length,standard=standard,
                                                          neck_diameter=getattr(args,"neck_diameter_mm",None))
            elif args.command == "reduced-shaft-arc-stud":
                script, result = reduced_shaft_arc_stud(dimensions,args.size,args.length_mm,args.state,args.tip_angle_deg,
                                                        args.stock_length_mm,args.collar_diameter_mm,args.collar_height_mm,
                                                        args.agreed_length,args.neck_diameter_mm,args.shallow_ferrule)
            elif args.command == "unthreaded-arc-stud":
                script, result = unthreaded_arc_stud(dimensions,args.size,args.length_mm,args.state,args.diameter_mm,
                                                      args.tip_angle_deg,args.stock_length_mm,args.collar_diameter_mm,
                                                      args.collar_height_mm,args.agreed_length)
            elif args.command == "internally-threaded-arc-stud":
                script, result = internally_threaded_arc_stud(dimensions,args.size,args.length_mm,args.state,args.diameter_mm,
                                                               args.tip_angle_deg,args.stock_length_mm,args.collar_diameter_mm,
                                                               args.collar_height_mm,args.agreed_length,args.bore_mode)
            elif args.command == "wire-rope-thimble":
                script, obj_mesh, result = formed_wire_rope_thimble(
                    dimensions,args.size,args.eye_width_mm,args.eye_length_mm,args.included_angle_deg,args.groove_width_mm,
                    args.groove_depth_mm,args.wall_thickness_mm,args.joint_gap_mm,args.end,args.truncation_mm,
                )
            elif args.command == "solid-wire-rope-thimble":
                script, obj_mesh, result = solid_wire_rope_thimble(
                    dimensions,args.size,args.outside_width_mm,args.outside_length_mm,args.groove_width_mm,
                    args.groove_depth_mm,args.pin_bore_mm,args.body_width_mm,args.heel_width_mm,
                    args.rotation_resistant_rope,
                )
            elif args.command == "oval-wire-rope-ferrule":
                script, obj_mesh, result = oval_wire_rope_ferrule(
                    dimensions,args.size,args.length_mm,args.bore_minor_mm,args.bore_major_mm,args.wall_mm,
                )
            elif args.command == "wire-rope-grip":
                script, obj_mesh, result = wire_rope_grip_design_1(dimensions,args.size,args.bridge_base_mm)
            elif args.command in ("standard-tube-clamp-body","heavy-tube-clamp-body","twin-tube-clamp-body"):
                script, result = tube_clamp_body(dimensions,args.size,args.surface,args.mounting_bore_mm,
                                                standard=standard,second_diameter=getattr(args,"second_diameter_mm",None))
            elif args.command == "worm-hose-clamp":
                script, obj_mesh, result = worm_hose_clamp(
                    dimensions,args.size,args.installed_diameter_mm,args.band_thickness_mm,args.screw_flats_mm,
                )
            elif args.command == "wood-screw":
                script, result = wood_screw(dimensions, args.size, positive_mm(args.length_mm, "Length"),
                                            standard, thread_length=args.thread_length_mm)
            elif args.command == "countersunk-screw" and standard == CURRENT_COUNTERSUNK_STANDARD:
                script, result = current_countersunk_screw(
                    dimensions, args.size, positive_mm(args.length_mm, "Length"), fully_threaded=args.fully_threaded)
            elif args.command == "countersunk-screw" and args.fully_threaded:
                raise ValueError("--fully-threaded requires the ISO 10642:2026 recipe")
            elif args.command == "dog-point-set-screw":
                script, result = headless_fastener(dimensions, args.size, positive_mm(args.length_mm, "Length"),
                                                   standard, dog_length=args.dog_length_mm)
            elif args.command in LENGTH_COMMANDS:
                inches = standard == INCH_BOLT_STANDARD
                units = "in" if inches else "mm"
                raw_length = getattr(args, "length_in", None) if inches else args.length_mm
                if raw_length is None:
                    raise ValueError(f"{standard} requires --length-{units}")
                length = positive_number(raw_length, f"Length ({units})")
                if args.command in PIN_COMMANDS:
                    build = pin_component
                elif args.command in ROLLER_COMMANDS:
                    build = bearing_roller
                elif args.command == "parallel-key":
                    build = parallel_key
                elif args.command == "guide-rail":
                    build = guide_rail
                elif args.command == "aluminium-bar":
                    build = aluminium_bar
                elif args.command in ("steel-tube", "aluminium-tube"):
                    build = stock_tube
                elif args.command == "steel-open-section":
                    build = steel_open_section
                elif args.command == "aluminium-open-section":
                    build = aluminium_open_section
                elif args.command == "aluminium-t-slot":
                    build = aluminium_t_slot
                elif args.command == "timber-section":
                    build = timber_section
                elif args.command == "staple":
                    build = staple
                elif args.command in HEADED_COMMANDS:
                    build = headed_fastener
                else:
                    build = headless_fastener
                script, result = build(dimensions, args.size, length, standard)
            else:
                script, result = bored_component(dimensions, args.size, standard,
                                                 washer_form=getattr(args, "washer_form", None))
            output = args.out.absolute()
            export_limit = EXPORT_LIMIT_BYTES
            if ((args.command == "v-ribbed-pulley" and args.grooves > 16) or
                    (args.command == "v-ribbed-belt" and args.ribs > 16)):
                # Large rounded profiles multiply indexed vertices by the number of grooves.
                export_limit *= 3
            if args.command == "grooved-metal-gasket":
                # Both grooves and conforming covers contribute indexed face records.
                mebibytes = math.ceil((2*result["grooves_per_face"] + 8)*result["circumferential_segments"]/96)
                export_limit = max(export_limit, mebibytes*1024**2)
            if args.command == "open-timing-belt":
                tooth_tracks = 1 if args.layout == "single" else 2
                export_limit = max(export_limit, math.ceil(result["pitch_count"])*tooth_tracks*256*1024)
            if args.command in ("profile-g-belt", "profile-g-pulley", "profile-h-belt", "imperial-timing-pulley"):
                export_limit = max(export_limit, args.teeth*256*1024)
            if args.command == "spur-gear":
                export_limit = max(export_limit, args.teeth*512*1024)
            if args.command == "straight-gear-rack":
                export_limit = max(export_limit, math.ceil(result["number_of_pitches"])*128*1024)
            if args.command == "imperial-timing-belt":
                tooth_tracks = 1 if args.layout == "single" else 2
                export_limit = max(export_limit, args.teeth*tooth_tracks*256*1024)
            result["free_space"] = generate_ifc(script, args.sculta_ifc, output, obj_mesh=obj_mesh,
                                                export_limit=export_limit)
            result["output"] = str(output)
        print(json.dumps(result, indent=2))
    except (KeyError, OSError, RuntimeError, TypeError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
