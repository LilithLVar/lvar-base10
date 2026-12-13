# L'Var Base-10 (`0–9, υ, ε, 人 -> 10`)

> **"Every base is Base-10 inside its own system."**

**L'Var Base-10** is an open numeral layout and input specification that
extends the standard keyboard number line and numpad with three additional
digits — **υ (Nort)**, **ε (Atan)**, and **人 (Awn)** — before carrying to
`10`. Thirteen single-glyph digits; the radix is written `10`, as it is in
every positional system.

This kit is the open standard: layout specification, HID encoding
specification, VIA keymaps, OEM diagrams and RFQ, box-insert copy, launch
copy, and reference drivers for Windows, macOS, and Linux. It is released
under the MIT licence. **Manufacture it, clone it, sell it — royalty-free.**
The conditions that make the standard a standard are interoperability ones:
keep the encoding exactly as specified, include the driver card in the box,
retain the licence notice, and do not brand your product as L'Var (the name
and logo are not licensed).

---

## 1. The digits

| Digit | Name | Unicode | UTF-8 |
| :---: | :--- | :--- | :--- |
| `0`–`9` | zero–nine | `U+0030`–`U+0039` | `30`–`39` |
| **υ** | Nort | `U+03C5` | `CF 85` |
| **ε** | Atan | `U+03B5` | `CE B5` |
| **人** | Awn | `U+4EBA` | `E4 BA BA` |
| **10** | Ten (carry) | — | `31 30` |

Nort, Atan, and Awn are digit names in their own right — they are not
"ten", "eleven", and "twelve". Counting runs 0–9, Nort, Atan, Awn, then
Ten, written `10`.

## 2. The layout

- **Unified number row (13 numeral keys + 2u Backspace = 15u):**
  `0 1 2 3 4 5 6 7 8 9 υ ε 人`, all numeral keys in L'Var blue (`#0066FF`)
  with white legends. Shifted legends: Shift+0 = `` ` ``,
  Shift+1–9 = `! @ # $ % ^ & * (`, Shift+υ = `)`, Shift+ε = `-`,
  Shift+人 = `=`. The `~` key is relocated to the bottom row, next to Fn.
- **6-row numpad (21 keys):** row 1 `Num Lock / * =`; row 2 `υ ε 人 -`;
  rows 3–4 `7 8 9` / `4 5 6` with a 2u-tall `+`; rows 5–6 `1 2 3` /
  2u `0` and `.` (Del) with a 2u-tall `Enter`. All operators are primary
  keys; nothing is hidden on an Fn layer. All numpad digit keys are blue.
- Known consequence of the layout as specified: `_` has no dedicated key,
  and `+` lives on the numpad. This is deliberate; do not "fix" it by
  moving digits or operators to an Fn layer.

Diagrams are in `oem-specs/diagrams/`. Note: the current diagram images
still show the superseded F16–F21 mapping and a few legend typos
("Printc", "Sorell Lock", υ drawn as Latin U, F6 mislabelled). The text
specification in this README and the RFQ govern until the images are
regenerated.

## 3. The encoding — digits are not function keys

υ, ε, and 人 are digits. **They must not be mapped to F13–F24 or any other
function-key usage.** Two encodings are specified; a compliant board
implements one of them, exactly, in wired, 2.4 GHz, and Bluetooth modes,
as the default on-board keymap (not a macro):

**Encoding U — Unicode page (preferred).** An additional HID collection on
the Unicode Usage Page (`0x10`), where the usage ID is the character code
itself: υ = `0x03C5`, ε = `0x03B5`, 人 = `0x4EBA`, from both number-row
and numpad positions. All other keys stay on the standard Keyboard/Keypad
Page (`0x07`). The host driver reads the Unicode collection.

**Encoding L — Language-key usages (open-mold compatible).** Standard
Keyboard/Keypad Page (`0x07`) language-key usages, mapped to the digit
characters by the host layout/driver:

| Position | Digit | HID usage | QMK/VIA |
| :--- | :---: | :--- | :--- |
| Number row | υ Nort | International1 `0x87` | `KC_INT1` |
| Number row | ε Atan | International2 `0x88` | `KC_INT2` |
| Number row | 人 Awn | International3 `0x89` | `KC_INT3` |
| Numpad | υ Nort | LANG1 `0x90` | `KC_LNG1` |
| Numpad | ε Atan | LANG2 `0x91` | `KC_LNG2` |
| Numpad | 人 Awn | LANG3 `0x92` | `KC_LNG3` |

Under either encoding, Shift+υ/ε/人 must reach the host with Shift intact
so the driver can produce `)`, `-`, `=` respectively.

Warning for Encoding L: without the L'Var host layout/driver installed,
International/LANG usages carry their Japanese/Korean meanings, including
input-method toggles. That is why the driver card goes in every box.

## 4. Drivers

Reference drivers are in `drivers/`. They implement Encoding L (the
encoding existing open-mold hardware can ship today) and are honest about
their limits — read the header of each file. Encoding U support is a raw
HID reader (`drivers/python/lvar_unicode_hid.py`, prototype): it needs the
board's VID/PID and a real Encoding U device to test against.

There are no signed installers yet. Until there are, do not print box
cards promising a 30-second install, and do not point a QR code at a domain
that does not resolve.

## 5. Kit contents

```text
lvar-base10-open-standard/
├── README.md
├── LICENSE                     # MIT + trademark notice
├── drivers/
│   ├── windows/lvar_base10_driver.ahk
│   ├── macos/lvar_base10_karabiner.json
│   ├── linux/lvar_base10.conf  # keyd
│   └── python/
│       ├── lvar_base10_driver.py      # Encoding L, evdev/pynput notes
│       └── lvar_unicode_hid.py        # Encoding U raw-HID prototype
├── firmware/via/
│   ├── lvar_base10_108key_keymap.json # Encoding L keymap export
│   └── lvar_base10_numpad_keymap.json
├── oem-specs/
│   ├── diagrams/               # spec images (see note in §2)
│   └── rfq/
│       ├── rfq.md              # full OEM RFQ incl. fulfilment
│       └── qr_box_insert_copy.md
└── marketing/launch_copy.md
```

The VIA files are keymap exports, not VIA keyboard definitions; they load
only against a matching definition (matrix + layout) from the OEM, with
the board's real VID/PID filled in.

## 6. Licence

MIT. Clone it, flood the market with it, propagate L'Var. Keep the
encoding exact, keep the driver card in the box, keep the notice, and
leave the L'Var name to L'Var.
