"""Sound playback engine — plays WAV files from sound packs."""
import json
import random
import threading
from pathlib import Path

import config


class SoundEngine:
    def __init__(self, cfg):
        self.cfg = cfg
        self._pygame_ok = False
        self._init_pygame()

    def _init_pygame(self):
        try:
            import pygame

            pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)
            self._pygame_ok = True
        except Exception:
            self._pygame_ok = False

    def _get_sound_files(self, intensity=1.0):
        pack_name = self.cfg.get("sound_pack", "pain")
        pack_dir = config.SOUNDS_DIR / pack_name
        manifest_file = pack_dir / "manifest.json"
        if not pack_dir.exists():
            return []

        if not manifest_file.exists():
            return list(pack_dir.glob("*.wav"))

        try:
            manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        except Exception:
            return list(pack_dir.glob("*.wav"))

        levels = manifest.get("intensity_levels", {})
        if intensity < 0.4 and "light" in levels:
            files = levels["light"]
        elif intensity < 0.75 and "medium" in levels:
            files = levels["medium"]
        elif "hard" in levels:
            files = levels["hard"]
        else:
            files = manifest.get("files", [])
        return [pack_dir / file for file in files if (pack_dir / file).exists()]

    def play(self, intensity=1.0):
        files = self._get_sound_files(intensity)
        if not files:
            print("[SlapPC] No sound files found in selected pack.")
            return

        sound_file = random.choice(files)
        volume = float(self.cfg.get("volume", 1.0)) * float(intensity)
        if self.cfg.get("rage_mode"):
            volume = min(1.0, volume * 1.4)

        def _play():
            try:
                if self._pygame_ok:
                    import pygame

                    snd = pygame.mixer.Sound(str(sound_file))
                    snd.set_volume(min(1.0, volume))
                    snd.play()
                else:
                    self._fallback_play(sound_file)
            except Exception:
                self._fallback_play(sound_file)

        threading.Thread(target=_play, daemon=True).start()

    def _fallback_play(self, filepath: Path):
        import os
        import platform

        system = platform.system()
        if system == "Linux":
            os.system(f"aplay '{filepath}' 2>/dev/null &")
        elif system == "Windows":
            try:
                import winsound

                winsound.PlaySound(str(filepath), winsound.SND_FILENAME | winsound.SND_ASYNC)
            except Exception:
                print("[SlapPC] No fallback player available on this platform.")
