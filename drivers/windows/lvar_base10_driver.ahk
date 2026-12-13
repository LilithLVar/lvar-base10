#Requires AutoHotkey v2.0
#SingleInstance Force
SendMode "Input"

; ==============================================================================
; L'Var Base-10 Reference Driver (Windows - AutoHotkey v2) - Encoding L
; "Every base is Base-10 inside its own system: 0-9, υ, ε, 人 -> 10"
; Digits: υ = Nort, ε = Atan, 人 = Awn. License: MIT
;
; Encoding L key positions (HID Keyboard/Keypad Page 0x07):
;   Number row υ/ε/人 = International1/2/3 (0x87/0x88/0x89)
;   Numpad     υ/ε/人 = LANG1/2/3          (0x90/0x91/0x92)
;
; Windows does not give these keys stable names, so this script binds them by
; scan code. The scan codes below are the usual JIS/Korean assignments and
; MUST be verified on real hardware: open AutoHotkey's Key History
; (double-click the tray icon -> View -> Key history), press each digit key,
; and correct the SC values if they differ on your board.
;   International1 SC073 | International2 SC070 | International3 SC07D
;   LANG1 (Hangul) SC072 | LANG2 (Hanja)  SC071 | LANG3 (Katakana) SC078
;
; Limits: this is a reference driver, not a signed installer. It does not
; auto-start. Ctrl/Alt/Win combinations with the digit keys are passed
; through untouched (only plain and Shift presses produce glyphs).
; ==============================================================================

A_IconTip := "L'Var Base-10 Driver Active (0-9, υ, ε, 人 -> 10)"

; Shift + 0 = backtick (primary 0 is native)
+0::SendText("``")

; Number row: υ Nort (Shift = ')'), ε Atan (Shift = '-'), 人 Awn (Shift = '=')
SC073::SendText("υ")
+SC073::SendText(")")
SC070::SendText("ε")
+SC070::SendText("-")
SC07D::SendText("人")
+SC07D::SendText("=")

; Numpad: υ Nort, ε Atan, 人 Awn (no shifted symbols on the numpad)
SC072::SendText("υ")
SC071::SendText("ε")
SC078::SendText("人")
