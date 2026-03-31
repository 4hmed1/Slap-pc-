"""
SlapPC — Slap your PC. It screams back.
Windows + Linux | Free + Open Source
Made by MAX Digital Studio · Pakistan 🇵🇰
"""
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import config
from detector import SlapDetector
from generate_sounds import generate_sounds
from sound_engine import SoundEngine


def main():
    print("  _____ _            ____   ____")
    print(" / ____| |          |  _ \\ / ___|")
    print("| (___ | | __ _ _ __| |_) | |    ")
    print(" \\___ \\| |/ _` | '_ \\  __/| |    ")
    print(" ____) | | (_| | |_) | |   | |___")
    print("|_____/|_|\\__,_| .__/|_|    \\____|")
    print("                | |  v1.0.0")
    print("                |_|  Made by MAX Digital Studio")
    print()

    cfg = config.load()
    sounds_dir = Path(__file__).parent / "sounds"
    generate_sounds(sounds_dir)

    engine = SoundEngine(cfg)

    if cfg.get("first_run", True):
        try:
            import onboarding

            done = threading.Event()
            onboarding.run_onboarding(cfg, lambda: done.set())
            done.wait()
        except Exception as exc:
            print(f"[SlapPC] Onboarding skipped: {exc}")
            cfg["first_run"] = False
            config.save(cfg)

    detector = SlapDetector(cfg, on_slap_callback=None)
    detector.start()

    try:
        from tray import TrayApp

        tray = TrayApp(cfg, engine, detector)
        tray.run()
    except ImportError as exc:
        detector.stop()
        print(f"[SlapPC] Tray dependency missing: {exc}")
        print("[SlapPC] Install pystray and Pillow: pip install pystray Pillow")
    except Exception as exc:
        detector.stop()
        print(f"[SlapPC] Tray failed to start: {exc}")
        print("[SlapPC] Try installing pystray and Pillow, then run again.")


if __name__ == "__main__":
    main()
