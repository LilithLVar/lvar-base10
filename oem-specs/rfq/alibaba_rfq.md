**Subject:** RFQ: L'Var Base-10 Mechanical & Membrane Keyboards / Numpads (0-9, υ, ε, 人 -> 10)

Hello,

We are launching a new commercial keyboard line built around the **L'Var Base-10** numbering system:

> *"Every base is Base-10 inside its own system: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, Nort, Atan, Awn -> 10."*

This layout adds 3 extra numeral keys (**υ/Nort**, **ε/Atan**, and **人/Awn**) seamlessly into the main number line and numpad, supported by our open-source UTF-8 driver stack (Windows, macOS, Linux). We are looking for an OEM manufacturing partner for initial prototype samples followed by bulk production runs, as well as fulfillment/3PL readiness for global e-commerce marketplaces (Temu, Amazon, Shopify).

Please refer to our attached **L'Var Base-10 OEM Specification Sheet** (`oem-specs/diagrams/`) for exact visual layout confirmation.

### 1. Exact L'Var Base-10 Key Layout Specifications
Both our full-size keyboard and standalone numpad require the following exact key arrangement:

* **Unified L'Var Base-10 Top Number Row (14 Keys Total / Standard 15u Width):**
  * **Keys 1–13 (Continuous Number Line):** `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `υ`, `ε`, `人` followed by a standard `2u` `Backspace`.
  * **Shift Legends on Shifted Keys:** Key `0` (`Shift` = `` ` ``), Key `υ` (`Shift` = `)`), Key `ε` (`Shift` = `-`), Key `人` (`Shift` = `=`).
  * **Relocated `~` Key:** Placed on the bottom modifier row (next to `Fn` / right `Ctrl`).
* **6-Row Integrated L'Var Base-10 Numpad (Preserving All Operators):**
  * **Row 1 (Top):** `Num Lock`, `/`, `*`, `=`
  * **Row 2:** `υ`, `ε`, `人`, `-`
  * **Row 3:** `7`, `8`, `9` + top half of `2u` `+`
  * **Row 4:** `4`, `5`, `6` + bottom half of `2u` `+`
  * **Row 5:** `1`, `2`, `3` + top half of `2u` `Enter`
  * **Row 6:** `2u` `0`, `.` + bottom half of `2u` `Enter`

### 2. Initial Prototype Requirements (Phase 1)
Please quote pricing, MOQ, and lead time for sample units using your closest existing **open-mold (public tooling)** hardware:

* **Model A – L'Var Base-10 Full-Size Mechanical Keyboard (108-Key / 6-Row Numpad):**
  * **Connectivity:** Tri-Mode (Wired USB-C + 2.4GHz Wireless Dongle + Bluetooth 5.1).
  * **Firmware / Remapping:** QMK / ZMK or VIA-compatible (must support mapping the 6 custom digit keys to USB HID Usage IDs `0x6B`–`0x70` / `F16`–`F21`, and you must provide the VIA `.json` keymap file).
  * **Switch Variants:** Standard MX hot-swap AND Low-Profile (Choc / Gateron Low-Profile) options.
* **Model B – L'Var Base-10 Standalone Numpad (21-Key / 6-Row Layout):**
  * **Connectivity:** Tri-Mode (USB-C + 2.4GHz + Bluetooth 5.1).
  * **Firmware / Remapping:** QMK / ZMK or VIA-compatible (supporting `F19`–`F21` scan codes for `υ`, `ε`, `人` on Row 2).
* **Custom Keycaps (for Prototypes):**
  * Custom Dye-Sublimation PBT keycaps (XDA or DSA uniform profile preferred for prototyping) printed with our custom L'Var Base-10 legends and shifted symbols from our vector artwork.

### 3. Future Bulk Production Roadmap (Phase 2)
Once prototype testing concludes, we plan to scale to bulk orders (300–500+ units for mechanical; 1,000–3,000+ units for membrane). Please provide rough budgetary estimates for:
1. **Bulk Mechanical & Low-Profile Mechanical:** Pre-flashed with our custom HID scan code keymap (`F16`–`F21`), custom keycap legends, and retail packaging featuring our QR driver card.
2. **Bulk Custom Membrane / Scissor-Switch:** Modified 108-key matrix featuring our exact 6-row numpad and unified L'Var Base-10 top number row, outputting HID `0x6B`–`0x70` over USB-C and 2.4GHz wireless. Please include estimated NRE/tooling fees and MOQ.

### 4. Logistics & Fulfillment Requirements
* Bulk/batch orders will be delivered **EXW Shenzhen** (or DDP local delivery) directly to our designated **3PL fulfillment warehouse in Shenzhen**.
* Each unit must be packed in an individual, drop-tested retail/mailer box with an external SKU barcode label ready for individual courier dispatch.

### 5. Information Needed in Your Reply
1. Your closest open-mold catalog options for 108-key keyboards (with 6-row numpad) and standalone 21-key numpads (standard & low-profile).
2. Confirmation of MCU chipsets used (e.g., STM32, RP2040, nRF52840) and VIA/QMK/ZMK support.
3. Sample unit pricing + air freight shipping cost to **Melbourne, Australia (VIC)**.
4. Custom keycap sample fee and production lead time.
