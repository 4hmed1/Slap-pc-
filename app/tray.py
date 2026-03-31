"""System tray icon and menu."""
import threading

import pystray
from PIL import Image, ImageDraw

import config


def make_tray_icon(slap_count=0):
    del slap_count
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([4, 4, 60, 60], fill=(220, 40, 40, 255))
    draw.rectangle([20, 22, 44, 50], fill=(255, 255, 255, 255))
    draw.ellipse([18, 15, 28, 28], fill=(255, 255, 255, 255))
    draw.ellipse([26, 12, 36, 25], fill=(255, 255, 255, 255))
    draw.ellipse([34, 14, 44, 27], fill=(255, 255, 255, 255))
    draw.ellipse([42, 18, 50, 30], fill=(255, 255, 255, 255))
    return img


class TrayApp:
    def __init__(self, cfg, engine, detector):
        self.cfg = cfg
        self.engine = engine
        self.detector = detector
        self.icon = None
        self._session_slaps = 0

    def on_slap(self, source, intensity, total):
        del source
        self._session_slaps += 1
        self.engine.play(intensity)
        config.save(self.cfg)
        if self.icon:
            self.icon.title = f"SlapPC {total} slaps"

    def _open_settings(self, icon=None, item=None):
        del icon, item
        import settings

        threading.Thread(target=settings.open_settings, args=(self.cfg,), daemon=True).start()

    def _toggle_rage(self, icon, item):
        del icon, item
        self.cfg["rage_mode"] = not self.cfg.get("rage_mode", False)
        config.save(self.cfg)

    def _set_pack(self, pack_name):
        def handler(icon, item):
            del icon, item
            self.cfg["sound_pack"] = pack_name
            config.save(self.cfg)

        return handler

    def _quit(self, icon, item):
        del item
        self.detector.stop()
        config.save(self.cfg)
        icon.stop()

    def run(self):
        slaps = int(self.cfg.get("slap_count_total", 0))
        menu = pystray.Menu(
            pystray.MenuItem("SlapPC", None, enabled=False),
            pystray.MenuItem(lambda item: f"Total slaps: {self.cfg.get('slap_count_total', 0)}", None, enabled=False),
            pystray.MenuItem(lambda item: f"Session slaps: {self._session_slaps}", None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(
                "Sound Pack",
                pystray.Menu(
                    pystray.MenuItem("Pain", self._set_pack("pain"), checked=lambda i: self.cfg.get("sound_pack") == "pain", radio=True),
                    pystray.MenuItem("Rage", self._set_pack("rage"), checked=lambda i: self.cfg.get("sound_pack") == "rage", radio=True),
                    pystray.MenuItem("Goat", self._set_pack("goat"), checked=lambda i: self.cfg.get("sound_pack") == "goat", radio=True),
                    pystray.MenuItem(
                        "Dramatic", self._set_pack("dramatic"), checked=lambda i: self.cfg.get("sound_pack") == "dramatic", radio=True
                    ),
                ),
            ),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Rage Mode", self._toggle_rage, checked=lambda item: self.cfg.get("rage_mode", False)),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Settings...", self._open_settings),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit SlapPC", self._quit),
        )
        self.icon = pystray.Icon("SlapPC", make_tray_icon(slaps), f"SlapPC {slaps} slaps", menu)
        self.detector.on_slap = self.on_slap
        self.icon.run()
