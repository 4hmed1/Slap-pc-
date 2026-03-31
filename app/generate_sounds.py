"""Generate built-in sound packs with Python stdlib only."""
import json
import math
import struct
import wave
from pathlib import Path

RATE = 44100


def write_wav(path: Path, samples):
    with wave.open(str(path), "w") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(RATE)
        data = b"".join(struct.pack("<h", max(-32767, min(32767, int(sample)))) for sample in samples)
        wav_file.writeframes(data)


def generate_sounds(sounds_dir):
    sounds_dir = Path(sounds_dir)

    def make_ow1():
        samples = []
        dur = 0.5
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 300 + 600 * (t / dur)
            env = math.exp(-t * 4) * 28000
            s = env * (
                math.sin(2 * math.pi * freq * t)
                + 0.4 * math.sin(2 * math.pi * freq * 2 * t)
                + 0.2 * math.sin(2 * math.pi * freq * 3 * t)
            )
            samples.append(s)
        return samples

    def make_ow2():
        samples = []
        dur = 0.4
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 500 + 300 * math.sin(t * 15) - 100 * (t / dur)
            env = 30000 * math.exp(-t * 5)
            samples.append(env * math.sin(2 * math.pi * freq * t))
        return samples

    def make_ouch():
        samples = []
        dur = 0.7
        for i in range(int(RATE * dur)):
            t = i / RATE
            if t < 0.3:
                freq = 250 + 400 * (t / 0.3)
                env = 28000 * (1 - abs(t - 0.15) / 0.15)
            else:
                tt = t - 0.3
                freq = 650 - 300 * (tt / 0.4)
                env = 20000 * math.exp(-tt * 6)
            samples.append(env * (math.sin(2 * math.pi * freq * t) + 0.5 * math.sin(2 * math.pi * freq * 1.5 * t)))
        return samples

    def make_stop():
        samples = []
        dur = 0.8
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 350 + 50 * math.sin(t * 8)
            env = 25000 * (1 - t / dur) * (1 - math.exp(-t * 10))
            s = env * (
                math.sin(2 * math.pi * freq * t)
                + 0.4 * math.sin(2 * math.pi * freq * 2 * t)
                + 0.15 * math.sin(2 * math.pi * freq * 3 * t)
            )
            samples.append(s)
        return samples

    def make_why():
        samples = []
        dur = 0.6
        peak = 0.35
        for i in range(int(RATE * dur)):
            t = i / RATE
            if t < peak:
                freq = 200 + 400 * (t / peak)
                env = 26000 * (t / peak)
            else:
                freq = 600 - 300 * ((t - peak) / (dur - peak))
                env = 26000 * math.exp(-(t - peak) * 4)
            samples.append(env * math.sin(2 * math.pi * freq * t))
        return samples

    def make_rage1():
        samples = []
        dur = 0.9
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 120 + 40 * math.sin(t * 6)
            env = 30000 * math.exp(-t * 1.5) * (1 - math.exp(-t * 12))
            s = env * (
                math.sin(2 * math.pi * freq * t)
                + 0.6 * math.sin(2 * math.pi * freq * 2 * t)
                + 0.4 * math.sin(2 * math.pi * freq * 3 * t)
                + 0.3 * math.sin(2 * math.pi * freq * 5 * t)
                + 0.2 * math.sin(2 * math.pi * freq * 7 * t)
            )
            samples.append(32767 * (2 / math.pi) * math.atan(s / 8000))
        return samples

    def make_rage2():
        samples = []
        dur = 1.0
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 180 + 60 * math.sin(t * 10)
            env = 28000 * (1 - t / dur) ** 0.5 * (1 - math.exp(-t * 8))
            s = env * (
                math.sin(2 * math.pi * freq * t)
                + 0.5 * math.sin(2 * math.pi * freq * 3 * t)
                + 0.3 * math.sin(2 * math.pi * freq * 5 * t)
            )
            samples.append(32767 * (2 / math.pi) * math.atan(s / 6000))
        return samples

    def make_rage3():
        samples = []
        dur = 0.5
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 200 + 300 * (1 - t / dur)
            env = 32000 * math.exp(-t * 5)
            s = env * (math.sin(2 * math.pi * freq * t) + 0.7 * math.sin(2 * math.pi * freq * 2.1 * t))
            samples.append(32767 * math.tanh(s / 10000))
        return samples

    def make_goat1():
        samples = []
        dur = 0.6
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 800 + 200 * math.sin(t * 22 * 2 * math.pi)
            env = 26000 * (1 - math.exp(-t * 20)) * math.exp(-t * 2)
            samples.append(env * (math.sin(2 * math.pi * freq * t) + 0.3 * math.sin(2 * math.pi * freq * 2 * t)))
        return samples

    def make_goat2():
        samples = []
        dur = 0.8
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 1000 - 400 * (t / dur) + 150 * math.sin(t * 18 * 2 * math.pi)
            env = 24000 * math.exp(-t * 2) * (1 - math.exp(-t * 15))
            samples.append(env * math.sin(2 * math.pi * freq * t))
        return samples

    def make_dramatic1():
        samples = []
        dur = 1.2
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 300 + 400 * (t / dur) + 30 * math.sin(t * 6 * 2 * math.pi)
            env = 28000 * (t / dur) * (1 - t / dur) * 4
            samples.append(env * (math.sin(2 * math.pi * freq * t) + 0.3 * math.sin(2 * math.pi * freq * 2 * t)))
        return samples

    def make_dramatic2():
        samples = []
        dur = 1.0
        for i in range(int(RATE * dur)):
            t = i / RATE
            freq = 600 - 200 * (t / dur) + 20 * math.sin(t * 5 * 2 * math.pi)
            env = 26000 * (1 - t / dur) ** 0.3 * (1 - math.exp(-t * 10))
            s = env * (
                math.sin(2 * math.pi * freq * t)
                + 0.4 * math.sin(2 * math.pi * freq * 1.5 * t)
                + 0.2 * math.sin(2 * math.pi * freq * 3 * t)
            )
            samples.append(s)
        return samples

    packs = {
        "pain": {
            "files": {
                "ow1.wav": make_ow1(),
                "ow2.wav": make_ow2(),
                "ouch1.wav": make_ouch(),
                "stop1.wav": make_stop(),
                "why1.wav": make_why(),
            },
            "manifest": {
                "id": "pain",
                "name": "Pain",
                "icon": "😱",
                "description": "Classic ow and ouch reactions",
                "files": ["ow1.wav", "ow2.wav", "ouch1.wav", "stop1.wav", "why1.wav"],
                "intensity_levels": {
                    "light": ["ow2.wav", "why1.wav"],
                    "medium": ["ow1.wav", "ouch1.wav"],
                    "hard": ["stop1.wav", "ouch1.wav"],
                },
            },
        },
        "rage": {
            "files": {"rage1.wav": make_rage1(), "rage2.wav": make_rage2(), "rage3.wav": make_rage3()},
            "manifest": {
                "id": "rage",
                "name": "Rage",
                "icon": "😤",
                "description": "Angry growls and screams",
                "files": ["rage1.wav", "rage2.wav", "rage3.wav"],
                "intensity_levels": {"light": ["rage3.wav"], "medium": ["rage1.wav"], "hard": ["rage2.wav", "rage1.wav"]},
            },
        },
        "goat": {
            "files": {"goat1.wav": make_goat1(), "goat2.wav": make_goat2()},
            "manifest": {
                "id": "goat",
                "name": "Goat",
                "icon": "🐐",
                "description": "Meme goat screams. Enough said.",
                "files": ["goat1.wav", "goat2.wav"],
                "intensity_levels": {"light": ["goat2.wav"], "medium": ["goat1.wav"], "hard": ["goat1.wav", "goat2.wav"]},
            },
        },
        "dramatic": {
            "files": {"dramatic1.wav": make_dramatic1(), "dramatic2.wav": make_dramatic2()},
            "manifest": {
                "id": "dramatic",
                "name": "Dramatic",
                "icon": "💀",
                "description": "Long suffering theatrical wails",
                "files": ["dramatic1.wav", "dramatic2.wav"],
                "intensity_levels": {
                    "light": ["dramatic2.wav"],
                    "medium": ["dramatic1.wav"],
                    "hard": ["dramatic1.wav", "dramatic2.wav"],
                },
            },
        },
    }

    for pack_name, pack_data in packs.items():
        pack_dir = sounds_dir / pack_name
        pack_dir.mkdir(parents=True, exist_ok=True)
        for filename, samples in pack_data["files"].items():
            filepath = pack_dir / filename
            if not filepath.exists():
                write_wav(filepath, samples)
        manifest_path = pack_dir / "manifest.json"
        if not manifest_path.exists():
            manifest_path.write_text(json.dumps(pack_data["manifest"], indent=2), encoding="utf-8")

    print("[SlapPC] Sound packs ready.")


if __name__ == "__main__":
    generate_sounds(Path(__file__).parent / "sounds")
