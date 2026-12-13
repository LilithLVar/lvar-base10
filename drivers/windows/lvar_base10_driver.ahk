#Requires AutoHotkey v2.0
#SingleInstance Force
SendMode "Input"

; ==============================================================================
; L'Var Base-10 Reference Driver (Windows - AutoHotkey v2)
; "Every base is Base-10 inside its own system: 0-9, Nort, Atan, Awn -> 10"
; License: MIT
; ==============================================================================

A_IconTip := "L'Var Base-10 Driver Active (0–9, Nort, Atan, Awn -> 10)"

; Key 0: Primary '0' (native), Shift + 0 = '`' (Backtick)
; Note: Shift+0 produces ')' on US layout, so we intercept that
+0::SendText("``")
return

; Key Nort (F16 / HID 0x6B): Primary 'υ', Shift + Nort = ')'
F16::SendText("υ")
return
+F16::SendText(")")
return

; Key Atan (F17 / HID 0x6C): Primary 'ε', Shift + Atan = '-'
F17::SendText("ε")
return
+F17::SendText("-")
return

; Key Awn (F18 / HID 0x6D): Primary '人', Shift + Awn = '='
F18::SendText("人")
return
+F18::SendText("=")
return

; 6-Row Numpad Extra Digits (F19 - F21)
F19::SendText("υ")
return
F20::SendText("ε")
return
F21::SendText("人")
return
