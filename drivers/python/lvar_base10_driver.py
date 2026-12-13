#!/usr/bin/env python3
"""
L'Var Base-10 Cross-Platform Reference Driver (Linux / Windows)
"Every base is Base-10 inside its own system: 0-9, Nort, Atan, Awn -> 10"
License: MIT
"""

from pynput import keyboard
from pynput.keyboard import Controller, Key, KeyCode

kb = Controller()
shift_pressed = False

LVAR_MAP = {
    Key.f16: ("υ", ")"),
    Key.f17: ("ε", "-"),
    Key.f18: ("人", "="),
    Key.f19: ("υ", "υ"),
    Key.f20: ("ε", "ε"),
    Key.f21: ("人", "人"),
}

def on_press(key):
    global shift_pressed
    if key in (Key.shift, Key.shift_l, Key.shift_r):
        shift_pressed = True
        return

    if key in LVAR_MAP:
        normal_char, shifted_char = LVAR_MAP[key]
        kb.type(shifted_char if shift_pressed else normal_char)
        return False

    if shift_pressed and isinstance(key, KeyCode) and key.char == ")":
        kb.type("`")
        return False

def on_release(key):
    global shift_pressed
    if key in (Key.shift, Key.shift_l, Key.shift_r):
        shift_pressed = False

if __name__ == "__main__":
    print("L'Var Base-10 Reference Driver running (0-9, Nort, Atan, Awn -> 10)...")
    print("Press Ctrl+C in terminal to stop.")
    with keyboard.Listener(on_press=on_press, on_release=on_release, suppress=False) as listener:
        listener.join()
