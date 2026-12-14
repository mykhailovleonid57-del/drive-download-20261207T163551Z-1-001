from pathlib import Path
from pygame import mixer


def load_sounds(keys):
    folder = Path(__file__).resolve().parent / "assets" / "sounds"
    sounds = {}
    for key, filename in keys.items():
        sounds[key] = mixer.Sound(str(folder / filename))
    return sounds
