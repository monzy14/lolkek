"""Звуки игры: Windows, Linux и macOS."""
import os
import shutil
import subprocess
import sys

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False

SOUNDS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sounds")
FILES = {"key": "key.wav", "win": "win.wav"}

# Linux: берётся первая найденная программа из списка
LINUX_PLAYERS = [
    ["paplay"],
    ["aplay", "-q"],
    ["pw-play"],
    ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet"],
]


def _find_player():
    if sys.platform == "darwin":
        return ["afplay"]
    for cmd in LINUX_PLAYERS:
        if shutil.which(cmd[0]):
            return cmd
    return None


PLAYER = _find_player()


def play_sound(sound_type: str) -> None:
    """Проигрывает звук 'key' или 'win'. Если проигрывателя нет, молчит."""
    if sound_type not in FILES:
        return
    path = os.path.join(SOUNDS_DIR, FILES[sound_type])
    try:
        if HAS_WINSOUND:
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        elif PLAYER:
            subprocess.Popen(PLAYER + [path],
                             stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)
    except Exception:
        pass
