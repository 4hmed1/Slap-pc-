"""Config management — loads/saves ~/.slappc/config.json."""
import json
from pathlib import Path

CONFIG_DIR = Path.home() / ".slappc"
CONFIG_FILE = CONFIG_DIR / "config.json"
SOUNDS_DIR = Path(__file__).parent / "sounds"

DEFAULTS = {
    "sensitivity": 6,
    "cooldown": 1.2,
    "volume": 1.0,
    "sound_pack": "pain",
    "mode_mic": True,
    "mode_keyboard": True,
    "mode_mouse": True,
    "mode_usb": False,
    "rage_mode": False,
    "launch_at_login": False,
    "slap_count_total": 0,
    "first_run": True,
}


def load():
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            merged = {**DEFAULTS, **data}
            save(merged)
            return merged
        except Exception:
            pass
    cfg = DEFAULTS.copy()
    save(cfg)
    return cfg


def save(cfg):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
