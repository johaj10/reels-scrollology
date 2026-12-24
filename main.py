# Copyright 2026 johaj10
# SPDX-License-Identifier: GPL-3.0-or-later
"""Reels Scrollology. Opens multiple Chrome windows each with an Instagram reels webpages and cycles through them, going to the next video.

Has only been tested on Windows. Pygetwindow has limited support on macOS or Linux.

Usage:
    - Set CHROME_PATH to the path of your Google Chrome installation
    - Verify that the IG_URL is correct
    - Set NUM_WINDOWS to number of windows to open
    - Run main.py
"""

import math
import platform
import subprocess
import time
from pathlib import Path

import pygetwindow
from pynput.keyboard import Controller, Key, Listener
from screeninfo import get_primary_monitor




CHROME_PATH = Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
IG_URL = 'https://instagram.com/reels'
NUM_WINDOWS = 4
DELAY = 5


running = True


def on_press(key) -> bool | None:
    global running

    if key == Key.esc or (hasattr(key, 'char') and key.char == 'q'):
        running = False
        return False

def open_windows(chrome_path: Path, url: str, count: int) -> None:
    for i in range(count):
        subprocess.Popen([chrome_path, '--new-window', url])

def close_windows(windows: list[pygetwindow.Window]) -> None:
    for win in windows:
        win.close()

def get_ig_windows() -> list[pygetwindow.Window]:
    return pygetwindow.getWindowsWithTitle('Instagram - Google Chrome')

def tile_windows(windows: list[pygetwindow.Window]) -> None:
    count = len(windows)

    if count == 0:
        return

    primary_screen = get_primary_monitor()
    screen_w = primary_screen.width
    screen_h = primary_screen.height

    cols = math.ceil(math.sqrt(count))
    rows = math.ceil(count / cols)

    win_w = screen_w // cols
    win_h = screen_h // rows

    for idx, win in enumerate(windows):
        if win.isMaximized or win.isMinimized:
            win.restore()

        col = idx % cols
        row = idx // cols

        win.moveTo(col * win_w, row * win_h)
        win.resizeTo(win_w, win_h)

def cycle_windows(windows: list[pygetwindow.Window], keyboard: Controller, delay: int) -> None:
    for win in windows:
        if not running:
            break

        win.activate()
        keyboard.tap(Key.down)

        time.sleep(delay)


def main_loop() -> None:
    if not platform.system() == 'Windows':
        print('WARNING: This script has only been tested on Windows.')


    keyboard = Controller()

    with Listener(on_press=on_press):
        open_windows(CHROME_PATH, IG_URL, NUM_WINDOWS)
        time.sleep(2)

        ig_wins = get_ig_windows()
        tile_windows(ig_wins)


        while running:
            cycle_windows(ig_wins, keyboard, DELAY)

        print('Shutting down!')
        close_windows(ig_wins)
        print('Goodbye!')




if __name__ == '__main__':
    main_loop()
