# L'Var Base-10 (`0–9, υ, ε, 人 -> 10`)

> **"Every base is Base-10 inside its own system."**

**L'Var Base-10** is an open, zero-restriction numeral layout and UTF-8 input specification that extends the standard keyboard number line and numpad with three additional digits—**υ** (Nort), **ε** (Atan), and **人** (Awn)—before carrying to `10`.

This repository contains the official open-standard hardware mapping, USB HID scan code specification, QMK/VIA keymap files, OEM factory diagrams, and cross-platform OS drivers (Windows, macOS, Linux).

---

## 1. Repository Structure

```text
lvar-base10-release-kit/
├── README.md                                  # Core specification & quick-start guide
├── LICENSE                                    # MIT Open-Source & Open-Hardware License
├── drivers/
│   ├── windows/
│   │   └── lvar_base10_driver.ahk             # AutoHotkey v2 standalone driver script
│   ├── macos/
│   │   └── lvar_base10_karabiner.json         # Karabiner-Elements IOKit rule
│   ├── linux/
│   │   └── lvar_base10.conf                   # Kernel-level keyd config (Wayland/X11/TTY)
│   └── python/
│       └── lvar_base10_driver.py              # Cross-platform pynput reference prototype
├── firmware/
│   └── via/
│       ├── lvar_base10_108key_keymap.json     # VIA keymap for full-size 108-key ANSI boards
│       └── lvar_base10_numpad_keymap.json     # VIA keymap for standalone 6-row numpads
├── oem-specs/
│   ├── diagrams/
│   │   ├── fullsize_108key_spec.png           # Full-size keyboard OEM diagram
│   │   ├── standalone_numpad_spec.png         # 6-row numpad OEM diagram
│   │   ├── keycap_legend_artwork.png          # 1u vector print guide for custom keycaps
│   │   └── qr_box_insert_card.png             # A6 double-sided retail box insert card
│   └── rfq/
│       ├── alibaba_rfq.md                     # Copy-pasteable Shenzhen OEM RFQ
│       └── qr_box_insert_copy.md              # Print text for A6 retail box insert
└── marketing/
    └── launch_copy.md                         # Temu/Amazon listing copy & viral social posts
```

---

## 2. The Numeral System

In positional notation, the radix of any counting system is always written as `10`. L'Var Base-10 operates with thirteen single-glyph digits before positional rollover:

| Decimal Value | L'Var Digit | Name | Unicode | UTF-8 Hex |
| :---: | :---: | :--- | :--- | :--- |
| `0`–`9` | `0`–`9` | Standard Arabic Numerals | `U+0030`–`U+0039` | `30`–`39` |
| `10` | **υ** | Nort | `U+03C5` | `CF 85` |
| `11` | **ε** | Atan | `U+03B5` | `CE B5` |
| `12` | **人** | Awn | `U+4EBA` | `E4 BA BA` |
| `13` | **10** | L'Var Ten (Rollover) | — | `31 30` |

---

## 3. USB HID Scan Code Specification

To guarantee plug-and-play compatibility across USB-C, 2.4GHz wireless dongles, and Bluetooth HID without custom firmware descriptors or OS shortcut collisions, compliant keyboards emit standard **USB HID Usage Page `0x07` (`F16`–`F21`)** scan codes:

| Digit | Physical Location | USB HID Usage | Usage ID (`0x07`) | QMK / VIA Code | Target UTF-8 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **υ** | Top Number Row | `Keyboard F16` | `0x6B` | `KC_F16` (`0x006B`) | `υ` (`U+03C5`, Nort) |
| **ε** | Top Number Row | `Keyboard F17` | `0x6C` | `KC_F17` (`0x006C`) | `ε` (`U+03B5`, Atan) |
| **人** | Top Number Row | `Keyboard F18` | `0x6D` | `KC_F18` (`0x006D`) | `人` (`U+4EBA`, Awn) |
| **υ** | Numpad Row 2 | `Keyboard F19` | `0x6E` | `KC_F19` (`0x006E`) | `υ` (`U+03C5`, Nort) |
| **ε** | Numpad Row 2 | `Keyboard F20` | `0x6F` | `KC_F20` (`0x006F`) | `ε` (`U+03B5`, Atan) |
| **人** | Numpad Row 2 | `Keyboard F21` | `0x70` | `KC_F21` (`0x0070`) | `人` (`U+4EBA`, Awn) |

---

## 4. License & OEM Manufacturing Notice

Pure mathematics and positional number systems belong to the public domain. All reference drivers, keymap files, and hardware layout specifications in this repository are released under the **MIT License**.

**Hardware Manufacturers & OEMs:** You are explicitly encouraged to manufacture, clone, bundle, and sell L'Var Base-10 keyboards and numpads royalty-free. Please retain the standard `0x6B`–`0x70` HID mapping and include the box insert card so end users have immediate access to the official drivers.
