# RFQ: Custom L'Var Base-10 Mechanical & Membrane Keyboards / Numpads (Prototype to Bulk OEM)

Hello,

We are developing a commercial hardware line featuring a custom L'Var numeric layout, adding three extra digit keys — **υ (Nort), ε (Atan), and 人 (Awn)** — alongside our in-house software driver, which maps those keys to the correct Unicode characters (U+03C5, U+03B5, U+4EBA).

We are looking for an OEM manufacturing partner for functional prototypes first, followed by bulk production once market validation is complete.

Please quote using your existing open-mold / public-tooling hardware wherever possible, and clearly separate any item that would require new tooling.

**Open standard:** the L'Var layout, keymap, and driver specification are released under the MIT licence. You are explicitly welcome to manufacture, clone, and sell keyboards and numpads using this layout royalty-free, including through your own marketplace stores. What we ask in return is interoperability: keep the Section 1 encoding exactly as specified and include our driver QR card in the box, so every board — ours or yours — works with the same driver. Leave the L'Var name to L'Var as a brand — do not present your products as made or endorsed by L'Var, and the logo is not licensed — but use L'Var as the noun for the system: "L'Var Base-10 keyboard" is exactly what we want your listing to say.

---

## 1. Keycode requirement — no function keys

υ, ε, and 人 are digits, not function keys. **Do not map them to F13–F24 or any other function-key usage.** Please quote both of the following encodings, separately, in wired, 2.4 GHz, and Bluetooth modes alike:

**Encoding U — Unicode page (preferred):** an additional HID collection on the Unicode Usage Page (0x10), where the usage ID is the character code itself: υ = usage 0x03C5, ε = usage 0x03B5, 人 = usage 0x4EBA, from both the number-row and numpad positions. All other keys remain on the standard Keyboard/Keypad Page (0x07) collection. Our driver reads the Unicode collection. Please state whether your firmware can declare a custom report descriptor of this kind in each connection mode, and quote any firmware NRE.

**Encoding L — Language-key usages (open-mold compatible):** standard Keyboard/Keypad Page (0x07) language-key usages, which our L'Var host layout/driver maps to the digit characters:

| Position | Key | Name | HID usage | Usage name |
|---|---|---|---|---|
| Number row | υ | Nort | 0x87 | Keyboard International1 |
| Number row | ε | Atan | 0x88 | Keyboard International2 |
| Number row | 人 | Awn | 0x89 | Keyboard International3 |
| Numpad | υ | Nort | 0x90 | Keyboard LANG1 |
| Numpad | ε | Atan | 0x91 | Keyboard LANG2 |
| Numpad | 人 | Awn | 0x92 | Keyboard LANG3 |

Under either encoding, Shift+υ, Shift+ε, and Shift+人 on the number row must reach the host with the Shift modifier intact, so our driver can produce `)`, `-`, and `=` respectively.

This must be the **default, on-board keymap** — not a macro. Please confirm you can test and report the actual HID reports sent in each connection mode before shipping samples.

## 2. Firmware — please quote whichever path your hardware genuinely supports

We understand these are different architectures, so please state plainly which one you are quoting:

- **Path 1 — Wired, open firmware:** QMK/VIA (or Vial) on RP2040/STM32 or similar. Please provide the VIA `.json` definition, confirm the Section 1 encodings can be assigned, and state whether firmware source and bootloader access are provided.
- **Path 2 — Tri-mode (USB-C + 2.4 GHz dongle + Bluetooth 5.1 or later):** ZMK, or your proprietary firmware with a desktop remapping tool. The remapper must be able to assign the Section 1 encodings, save the keymap on-board, and work without the tool running afterwards. Please name the MCU/radio chipset (e.g. nRF52840 or other), battery capacity, and expected battery life.

If you offer tri-mode *and* QMK/VIA together, please explain the architecture (e.g. dual-MCU) rather than simply confirming both.

## 3. Phase 1 prototypes

Please quote sample pricing, MOQ, and lead time for **2–5 units of each** model you can supply.

### Model A — Full-size mechanical keyboard (108-key ANSI, unified L'Var number line)

Our preferred layout is specified below and in the attached specification sheet. It fits a standard 15u number row and a standard full-size case (approx. 445 × 138 mm) with no widening:

- **Number row (13 numeral keys + 2u Backspace = 15u):** `0 1 2 3 4 5 6 7 8 9 υ ε 人` followed by a standard 2u Backspace. All 13 numeral keys in L'Var mustard (#D9A404) with dark legends; remaining keys standard ANSI colourway.
- **Shifted legends on the number row, exactly as drawn:** Shift+0 = `` ` ``, Shift+1–9 = `! @ # $ % ^ & * (`, Shift+υ = `)`, Shift+ε = `-`, Shift+人 = `=`. Do not move any of these to an Fn layer.
- **Integrated numpad (21 keys, 6 rows), exactly as drawn:** row 1 `Num Lock / * =`; row 2 `υ ε 人 -`; rows 3–4 `7 8 9` / `4 5 6` with a 2u-tall `+` spanning rows 3–4; rows 5–6 `1 2 3` / 2u `0` and `.` (Del) with a 2u-tall `Enter` spanning rows 5–6. All standard operators (`/ * = - + Enter`) are retained as primary keys in the positions shown — do not move any of them to an Fn layer. All numpad digit keys (0–9, υ, ε, 人) in the same L'Var mustard.
- **Bottom row, as drawn:** `Ctrl`, blank/Win, `Alt`, Space, `Alt`, `Fn`, `~`, `Ctrl`. Please confirm the HID usage of the `~` key and the blank/Win key.
- Standard legends elsewhere, spelled correctly: Print Screen, Scroll Lock, Pause.
- Hot-swap MX switches; please quote a low-profile variant (Choc or Gateron Low-Profile) as a **separate** model/PCB, stating stem and socket type, as keycap compatibility differs — we do not expect one PCB to accept both switch families.
- If your open-mold PCB cannot support this exact matrix, please say so plainly, send your closest layout diagram, and quote any PCB revision as itemised NRE.
- Please state case material, plate material, stabiliser type, polling rate, NKRO, connectivity, MCU/radio chipset, and battery capacity.

### Model B — Standalone mechanical numpad (21-key class)

- Tri-mode preferred (USB-C + 2.4 GHz + Bluetooth); wired QMK/VIA also acceptable as a separate quote.
- Same 21-key layout as Model A's integrated numpad, in the same key positions and order as the attached sheet. If your open-mold numpad differs, please send your layout diagram showing exactly where each key sits, and do not move keys to an Fn layer.
- Hot-swap MX; low-profile variant quoted separately if available.

### Custom keycaps (prototypes)

- PBT, XDA or DSA uniform profile preferred, with υ, ε, 人 legends from our vector artwork (.svg/.ai). Note υ is Greek small letter upsilon (U+03C5), **not** Latin u/U — please print from our vector file, not from a font substitution. The 26 blue numeral keys (13 number-row + 13 numpad digit keys) carry **dark legends on #D9A404 blue**, so standard dye-sublimation will not work for those; please quote reverse dye-sublimation, double-shot, or UV printing for the blue keys and state which process, its durability, and its MOQ.
- Please confirm: minimum order per legend, sample fee, lead time, and whether you will send a digital proof and a photo of the first printed samples for approval before the full sample run.
- Low-profile keycaps quoted separately, with stem compatibility stated.

## 4. Phase 2 bulk production (budgetary estimates)

Once prototype testing concludes, we plan to scale. Please provide rough budgetary unit pricing at each tier, with NRE/tooling itemised separately (PCB, plate, case mould, membrane, keycap moulds, firmware work, packaging):

1. **Mechanical and low-profile mechanical:** 100 / 300 / 500 units, pre-flashed with our keymap and custom keycap legends.
2. **Membrane / scissor-switch:** 1,000 / 3,000 / 5,000 units, same 108-key unified L'Var layout as Model A, using the Section 1 encodings (state which of Encoding U or L your membrane controller can support) over USB-C and 2.4 GHz. Please state honestly the MOQ at which membrane tooling becomes economical.

## 5. Compliance, quality, and commercial terms

- Radio/electrical test reports available (FCC/CE or equivalent) for the wireless models — we will need these for Australian RCM/ACMA compliance. Battery UN38.3 documentation for shipping.
- Warranty period, acceptable defect rate, and availability of spare PCBs, switches, dongles, and keycaps.
- Sample and bulk pricing with shipping to **Melbourne, Australia (VIC)** — please state Incoterms (EXW/FOB/DDP) and freight cost separately.
- Payment terms for samples and for bulk, and production lead time at each tier.
- Our artwork, keymap, and layout specification are MIT-licensed (see Open standard above): manufacture and resale by you or others is welcome, with the copyright/permission notice retained and the Section 1 encoding kept exact. Please confirm who owns any tooling we pay for.

## 6. Fulfilment and marketplace selling (Temu and others)

We plan to sell through Temu (semi-managed / local seller), Shopify, eBay, and Amazon, and we do not want to warehouse or ship orders ourselves. Please quote each of these routes you can genuinely support, separately:

1. **Bulk to our 3PL:** DDP delivery of bulk stock to a third-party warehouse in Melbourne, Australia (and, if available, US/EU warehouses), retail-packaged with barcode/UPC labels applied, ready for pick-and-pack.
2. **Per-order fulfilment / dropshipping by you:** you hold finished stock and ship individual customer orders, with order integration or API/CSV order import for Temu, Shopify, eBay, and Amazon, tracking upload within 24 hours, and dispatch within 2 business days. State where stock is held, per-order pick/pack fees, storage fees and free-storage period, shipping cost and delivery time to Australia/US/EU, and how returns and warranty replacements are handled.
3. **Temu fully-managed consignment:** delivery of stock to Temu's warehouse in China under the fully-managed model, if you already supply Temu this way. State who holds the Temu seller account and who sets the supply price. (Listing and selling your own L'Var-layout boards is welcome under the MIT licence; the L'Var name/logo may not be used to brand them.)

For all routes: retail packaging suitable for marketplace fulfilment (barcode, rating label, manual with driver download instructions), serial/lot numbering, and a returns process that does not require customers to ship to China.

## 7. Information needed in your reply

1. Your open-mold catalogue / layout diagrams for 108-key keyboards and 21-key numpads, standard and low-profile.
2. MCU/radio chipset per model, and which firmware path (Section 2) you are quoting.
3. Confirmation of which Section 1 encoding (U, L, or both) can be the default on-board mapping in every connection mode, with Shift passed through on υ/ε/人. No function-key mapping for the digit keys.
4. Sample unit pricing, MOQ, lead time, and shipping to Melbourne.
5. Custom keycap sample fee, MOQ per legend, and lead time.
6. Budgetary bulk pricing and itemised NRE/tooling as in Section 4.
7. Which fulfilment routes in Section 6 you can support, with fees, stock locations, and marketplace integrations stated.

Vector artwork for the custom legends and our exact keymap are ready to share once we have your layout diagrams.

Best regards,

**Lilith Elizabeth L'Var**
Founder & Principal Researcher, L'Var Institute for Coherence Dynamics
Mulgrave, Melbourne (Naarm), Australia
[Email] · [WhatsApp / WeChat]
