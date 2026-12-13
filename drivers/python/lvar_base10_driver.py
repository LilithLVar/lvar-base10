#!/usr/bin/env python3
"""
L'Var Base-10 reference driver (Linux, evdev) - Encoding L
"Every base is Base-10 inside its own system: 0-9, υ, ε, 人 -> 10"
Digits: υ = Nort, ε = Atan, 人 = Awn. License: MIT

Reads Encoding L key events directly from evdev and types the glyphs via
uinput. Unlike a pynput listener, evdev grabs the device, so the original
language-key event does not leak through to applications.

Requires: pip install evdev; read access to /dev/input/event* (input group)
and /dev/uinput. Select the board with --device /dev/input/eventN
(see `evtest` / `libinput list-devices`).

Status: reference implementation. Verify the evdev key names against your
board (`evtest` while pressing υ/ε/人) before relying on it.
"""

import argparse
import sys

try:
    import evdev
    from evdev import ecodes, UInput
except ImportError:
    sys.exit("evdev not installed: pip install evdev")

# Encoding L: number row International1/2/3, numpad LANG1/2/3.
# evdev names for those usages (verify on hardware):
DIGITS = {
    ecodes.KEY_RO: ("υ", ")"),        # International1, number-row Nort
    ecodes.KEY_KATAKANA: ("ε", "-"),  # International2, number-row Atan
    ecodes.KEY_YEN: ("人", "="),       # International3, number-row Awn
    ecodes.KEY_HANGEUL: ("υ", "υ"),   # LANG1, numpad Nort
    ecodes.KEY_HANJA: ("ε", "ε"),     # LANG2, numpad Atan
    # LANG3 (numpad Awn): add the ecodes name your board reports, e.g.
    # ecodes.KEY_KATAKANAHIRAGANA: ("人", "人"),
}

SHIFT_KEYS = {ecodes.KEY_LEFTSHIFT, ecodes.KEY_RIGHTSHIFT}


def type_text(ui, text):
    # uinput cannot type arbitrary Unicode directly; use the clipboard-free
    # compose approach of the host layout, or xdotool type on X11.
    # Reference behaviour: emit via `keyd input` if available.
    import subprocess
    subprocess.run(["keyd", "input", text], check=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--device", required=True, help="/dev/input/eventN for the L'Var board")
    args = ap.parse_args()

    dev = evdev.InputDevice(args.device)
    dev.grab()
    shift = False
    print(f"L'Var Base-10 driver on {dev.name} (Ctrl+C to stop)")
    try:
        for event in dev.read_loop():
            if event.type != ecodes.EV_KEY:
                continue
            if event.code in SHIFT_KEYS:
                shift = event.value != 0
                continue
            if event.value == 1 and event.code in DIGITS:  # key down only
                normal, shifted = DIGITS[event.code]
                type_text(None, shifted if shift else normal)
            elif event.value == 1 and shift and event.code == ecodes.KEY_0:
                type_text(None, "`")
            # NOTE: grabbing the device means non-digit keys must be
            # re-emitted through uinput for the board to keep working.
            # That forwarding is intentionally left to the production
            # driver; use the keyd config for daily driving on Linux.
    except KeyboardInterrupt:
        pass
    finally:
        dev.ungrab()


if __name__ == "__main__":
    main()
