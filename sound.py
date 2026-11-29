"""Звуки игры (работают только на Windows)."""
import os

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False

SOUNDS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sounds")
FILES = {"key": "key.wav", "win": "win.wav"}


def play_sound(sound_type: str) -> None:
    """Проигрывает звук 'key' или 'win'. На других ОС молчит."""
    if not HAS_WINSOUND or sound_type not in FILES:
        return
    try:
        path = os.path.join(SOUNDS_DIR, FILES[sound_type])
        winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    except Exception:
        pass
