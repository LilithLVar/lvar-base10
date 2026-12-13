#!/usr/bin/env python3
"""
L'Var Base-10 Encoding U reader - PROTOTYPE
"Every base is Base-10 inside its own system: 0-9, υ, ε, 人 -> 10"
Digits: υ = Nort (U+03C5), ε = Atan (U+03B5), 人 = Awn (U+4EBA). License: MIT

Encoding U boards expose an extra HID collection on the Unicode Usage
Page (0x10) where the usage ID is the character code itself. No OS reads
that page natively; this prototype opens the raw HID interface with
hidapi and prints the digits it sees.

Requires: pip install hidapi, and a real Encoding U board to test against
(VID/PID from the OEM). Report format (report ID, modifier byte position,
usage width) must be confirmed against the board's report descriptor -
the parsing below assumes 16-bit usages after a 1-byte report ID and a
1-byte modifier field, which is a starting point, not a guarantee.
"""

import argparse
import sys

try:
    import hid
except ImportError:
    sys.exit("hidapi not installed: pip install hidapi")

DIGITS = {0x03C5: ("υ", ")"), 0x03B5: ("ε", "-"), 0x4EBA: ("人", "=")}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--vid", type=lambda s: int(s, 16), required=True)
    ap.add_argument("--pid", type=lambda s: int(s, 16), required=True)
    args = ap.parse_args()

    dev = hid.device()
    dev.open(args.vid, args.pid)
    dev.set_nonblocking(False)
    print("Listening for Encoding U digits (Ctrl+C to stop)...")
    seen = set()
    try:
        while True:
            report = dev.read(64)
            if not report:
                continue
            shift = bool(report[1] & 0x22) if len(report) > 1 else False
            usages = set()
            for i in range(2, len(report) - 1, 2):
                usage = report[i] | (report[i + 1] << 8)
                if usage in DIGITS:
                    usages.add(usage)
            for usage in usages - seen:
                normal, shifted = DIGITS[usage]
                print(shifted if shift else normal, end="", flush=True)
            seen = usages
    except KeyboardInterrupt:
        print()
    finally:
        dev.close()


if __name__ == "__main__":
    main()
