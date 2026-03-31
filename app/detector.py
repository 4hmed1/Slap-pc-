"""Slap detection engines for mic, keyboard, and mouse."""
import threading
import time


class SlapDetector:
    def __init__(self, config, on_slap_callback):
        self.config = config
        self.on_slap = on_slap_callback
        self._running = False
        self._last_slap = 0.0
        self._key_times = []
        self._click_times = []

    def _can_fire(self):
        now = time.time()
        if now - self._last_slap >= float(self.config.get("cooldown", 1.2)):
            self._last_slap = now
            return True
        return False

    def _fire(self, source, intensity=1.0):
        if self._can_fire():
            self.config["slap_count_total"] = int(self.config.get("slap_count_total", 0)) + 1
            if callable(self.on_slap):
                self.on_slap(source, intensity, self.config["slap_count_total"])

    def _mic_thread(self):
        """STA/LTA slap detection on microphone input."""
        try:
            import numpy as np
            import sounddevice as sd
        except ImportError:
            print("[SlapPC] Mic mode disabled: install sounddevice and numpy.")
            return

        try:
            rate = 44100
            chunk = 1024
            short_window = 50
            long_window = 500
            short_n = int(rate * short_window / 1000)
            long_n = int(rate * long_window / 1000)
            buffer = np.zeros(long_n)

            def audio_callback(indata, frames, time_info, status):
                del frames, time_info, status
                nonlocal buffer
                if not self._running:
                    return
                chunk_sq = indata[:, 0] ** 2
                buffer = np.roll(buffer, -len(chunk_sq))
                buffer[-len(chunk_sq):] = chunk_sq

                sta = np.mean(buffer[-short_n:])
                lta = np.mean(buffer) + 1e-10
                ratio = sta / lta
                threshold = 14 - int(self.config.get("sensitivity", 6))

                if ratio > threshold:
                    intensity = min(1.0, float(ratio / (threshold * 2.5)))
                    self._fire("mic", intensity)

            with sd.InputStream(callback=audio_callback, channels=1, samplerate=rate, blocksize=chunk):
                while self._running:
                    time.sleep(0.1)
        except Exception as exc:
            print(f"[SlapPC] Mic error: {exc}")

    def _keyboard_thread(self):
        """Detect rage typing (7 keys in 400ms)."""
        try:
            from pynput import keyboard
        except ImportError:
            print("[SlapPC] Keyboard mode disabled: install pynput.")
            return

        window = 0.4
        threshold = 7

        def on_press(key):
            del key
            if not self._running:
                return False
            now = time.time()
            self._key_times.append(now)
            self._key_times[:] = [t for t in self._key_times if now - t < window]
            if len(self._key_times) >= threshold:
                self._key_times.clear()
                self._fire("keyboard", 0.8)
            return True

        try:
            with keyboard.Listener(on_press=on_press) as listener:
                while self._running:
                    time.sleep(0.1)
                listener.stop()
        except Exception as exc:
            print(f"[SlapPC] Keyboard error: {exc}")

    def _mouse_thread(self):
        """Detect rage clicking (4 clicks in 500ms)."""
        try:
            from pynput import mouse
        except ImportError:
            print("[SlapPC] Mouse mode disabled: install pynput.")
            return

        window = 0.5
        threshold = 4

        def on_click(x, y, button, pressed):
            del x, y, button
            if not self._running:
                return False
            if pressed:
                now = time.time()
                self._click_times.append(now)
                self._click_times[:] = [t for t in self._click_times if now - t < window]
                if len(self._click_times) >= threshold:
                    self._click_times.clear()
                    self._fire("mouse", 0.7)
            return True

        try:
            with mouse.Listener(on_click=on_click) as listener:
                while self._running:
                    time.sleep(0.1)
                listener.stop()
        except Exception as exc:
            print(f"[SlapPC] Mouse error: {exc}")

    def start(self):
        self._running = True
        threads = []
        if self.config.get("mode_mic", True):
            threads.append(threading.Thread(target=self._mic_thread, daemon=True))
        if self.config.get("mode_keyboard", True):
            threads.append(threading.Thread(target=self._keyboard_thread, daemon=True))
        if self.config.get("mode_mouse", True):
            threads.append(threading.Thread(target=self._mouse_thread, daemon=True))
        for thread in threads:
            thread.start()

    def stop(self):
        self._running = False
