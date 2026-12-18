#!/usr/bin/env python3
"""IPC-2221 helper: trace width from current, and conductor spacing lookup.

Trace width uses the IPC-2221 curve fit:
    I = k * dT^0.44 * A^0.725      (A in mil^2, I in A, dT in degC)
    k = 0.048 external layers, 0.024 internal layers
    width_mil = A / (copper_oz * 1.378)

Valid range of the underlying charts (extrapolation outside is unreliable):
    up to 35 A, width up to 400 mil, dT 10-100 degC, copper 0.5-3 oz.
IPC-2221 is conservative (especially for internal layers). IPC-2152 (2009) is
the newer standard; use it or a thermal simulation for tight or high-current
designs.

Spacing lookup transcribes IPC-2221C (Dec 2023) Table 6-1 as published in the
KiCad PCB Calculator source. Older revisions (IPC-2221A/B) label columns
B1-B4, A5-A7. IPC-2221 is a functional-spacing guide, NOT a safety standard:
mains / hazardous-voltage isolation must follow IEC 62368-1 (or the product
standard) and be reviewed by a qualified engineer.

Standard library only. No files are written.

Examples:
    python3 ipc2221.py width --current 1 --rise 10 --oz 1
    python3 ipc2221.py width --current 3 --rise 20 --oz 2 --internal
    python3 ipc2221.py current --width-mm 0.5 --rise 10 --oz 1
    python3 ipc2221.py spacing --volts 48
    python3 ipc2221.py selftest
"""
import argparse
import sys

MIL_PER_OZ = 1.378
MM_PER_MIL = 0.0254
B_EXP = 0.44
C_EXP = 0.725

# Columns per IPC-2221C as labelled in KiCad's calculator source.
COLUMNS = {
    "B1": "Internal conductors",
    "B2": "External, uncoated, sea level to 3050 m",
    "B3": "External, uncoated, over 3050 m or vacuum",
    "B4": "External, permanent polymer coating (any elevation)",
    "B5": "External, conformal coating (any elevation or vacuum)",
    "A6": "Component lead/termination, conformal coating (any elevation or vacuum)",
    "A7": "Component lead/termination, uncoated, sea level to 3050 m",
    "A8": "Component lead/termination, uncoated, over 3050 m or vacuum",
}
ORDER = ["B1", "B2", "B3", "B4", "B5", "A6", "A7", "A8"]
# (upper voltage of band, [mm per column in ORDER])
TABLE = [
    (15,  [0.05, 0.1,  0.1,  0.075, 0.075, 0.13, 0.13, 0.13]),
    (30,  [0.05, 0.1,  0.1,  0.075, 0.075, 0.13, 0.25, 0.25]),
    (50,  [0.1,  0.64, 0.64, 0.3,   0.13,  0.13, 0.4,  0.8]),
    (100, [0.1,  0.64, 1.5,  0.3,   0.13,  0.13, 0.5,  1.0]),
    (150, [0.2,  0.64, 3.2,  0.8,   0.4,   0.4,  0.8,  1.6]),
    (170, [0.2,  1.25, 3.2,  0.8,   0.4,   0.4,  0.8,  1.6]),
    (250, [0.2,  1.25, 6.4,  0.8,   0.4,   0.4,  0.8,  1.6]),
    (300, [0.2,  1.25, 12.5, 0.8,   0.4,   0.4,  0.8,  1.6]),
    (500, [0.25, 2.5,  12.5, 1.6,   0.8,   0.8,  1.5,  3.0]),
]
PER_VOLT_OVER_500 = [0.0025, 0.005, 0.025, 0.00305, 0.00305, 0.00305, 0.00305, 0.0061]


def k_for(internal):
    return 0.024 if internal else 0.048


def area_mil2(current, rise, internal):
    if current <= 0 or rise <= 0:
        raise ValueError("current and rise must be > 0")
    return (current / (k_for(internal) * rise ** B_EXP)) ** (1.0 / C_EXP)


def width_mil(current, rise, oz, internal=False):
    if oz <= 0:
        raise ValueError("copper weight must be > 0")
    return area_mil2(current, rise, internal) / (oz * MIL_PER_OZ)


def current_for_width(width_mil_, rise, oz, internal=False):
    area = width_mil_ * oz * MIL_PER_OZ
    return k_for(internal) * rise ** B_EXP * area ** C_EXP


def spacing_mm(volts):
    """Return list of mm values (ORDER) for peak/DC working voltage."""
    if volts < 0:
        raise ValueError("volts must be >= 0")
    for upper, vals in TABLE:
        if volts <= upper:
            return list(vals)
    base = TABLE[-1][1]
    return [b + p * (volts - 500) for b, p in zip(base, PER_VOLT_OVER_500)]


def range_warnings(current, rise, oz, w_mil):
    warns = []
    if current > 35:
        warns.append("current > 35 A: outside IPC-2221 chart data")
    if not 10 <= rise <= 100:
        warns.append("temperature rise outside 10-100 degC chart data")
    if not 0.5 <= oz <= 3:
        warns.append("copper outside 0.5-3 oz chart data")
    if w_mil > 400:
        warns.append("width > 400 mil: outside chart data")
    return warns


def cmd_width(a):
    w = width_mil(a.current, a.rise, a.oz, a.internal)
    layer = "internal" if a.internal else "external"
    print(f"IPC-2221 {layer}, {a.current} A, dT {a.rise} degC, {a.oz} oz copper")
    print(f"  cross-section : {area_mil2(a.current, a.rise, a.internal):.1f} mil^2")
    print(f"  min width     : {w:.1f} mil = {w * MM_PER_MIL:.3f} mm")
    for msg in range_warnings(a.current, a.rise, a.oz, w):
        print(f"  WARNING: {msg}")
    print("  Note: add margin; check voltage drop and IPC-2152 for tight designs.")


def cmd_current(a):
    w = a.width_mm / MM_PER_MIL if a.width_mm is not None else a.width_mil
    i = current_for_width(w, a.rise, a.oz, a.internal)
    print(f"{w:.1f} mil ({w * MM_PER_MIL:.3f} mm), {a.oz} oz, dT {a.rise} degC, "
          f"{'internal' if a.internal else 'external'}: max ~{i:.2f} A")
    for msg in range_warnings(i, a.rise, a.oz, w):
        print(f"  WARNING: {msg}")


def cmd_spacing(a):
    vals = spacing_mm(a.volts)
    print(f"IPC-2221C Table 6-1 minimum spacing for {a.volts} V (DC or AC peak):")
    for col, v in zip(ORDER, vals):
        print(f"  {col}  {v:7.3f} mm  {COLUMNS[col]}")
    if a.volts > 30:
        print("WARNING: IPC-2221 is not a safety standard. For mains or any hazardous")
        print("voltage, creepage/clearance come from IEC 62368-1 (or the product")
        print("standard) and need review by a qualified electrical engineer.")


def cmd_selftest(_a):
    w = width_mil(1, 10, 1)
    assert 11.0 < w < 12.6, w                      # ~11.8 mil / 0.30 mm
    assert abs(width_mil(1, 10, 1, True) / w - 2 ** (1 / C_EXP)) < 1e-9
    assert abs(current_for_width(w, 10, 1) - 1) < 1e-9
    assert spacing_mm(12)[1] == 0.1
    assert spacing_mm(48)[1] == 0.64
    assert spacing_mm(300)[1] == 1.25
    assert abs(spacing_mm(600)[1] - 3.0) < 1e-9    # 2.5 + 100*0.005
    print(f"selftest OK (1 A / 10 degC / 1 oz external = {w:.2f} mil)")


def main(argv=None):
    p = argparse.ArgumentParser(description="IPC-2221 trace width and spacing helper")
    sub = p.add_subparsers(dest="cmd", required=True)

    pw = sub.add_parser("width", help="minimum trace width for a current")
    pw.add_argument("--current", type=float, required=True, help="amps (RMS/DC)")
    pw.add_argument("--rise", type=float, default=10.0, help="temp rise degC (default 10)")
    pw.add_argument("--oz", type=float, default=1.0, help="copper oz/ft^2 (default 1)")
    pw.add_argument("--internal", action="store_true", help="internal layer (k=0.024)")
    pw.set_defaults(func=cmd_width)

    pc = sub.add_parser("current", help="max current for a trace width")
    g = pc.add_mutually_exclusive_group(required=True)
    g.add_argument("--width-mm", type=float)
    g.add_argument("--width-mil", type=float)
    pc.add_argument("--rise", type=float, default=10.0)
    pc.add_argument("--oz", type=float, default=1.0)
    pc.add_argument("--internal", action="store_true")
    pc.set_defaults(func=cmd_current)

    ps = sub.add_parser("spacing", help="IPC-2221C conductor spacing lookup")
    ps.add_argument("--volts", type=float, required=True, help="DC or AC peak volts")
    ps.set_defaults(func=cmd_spacing)

    pt = sub.add_parser("selftest", help="run built-in checks")
    pt.set_defaults(func=cmd_selftest)

    a = p.parse_args(argv)
    try:
        a.func(a)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
