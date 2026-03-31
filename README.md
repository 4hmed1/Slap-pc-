# 👋 SlapPC

**Slap your PC. It screams back.**

The Windows + Linux answer to SlapMac. Free. Open source. No BS.

> SlapMac FAQ: "Is there a Windows version?" → **"No."**
> We exist because of that answer.

## Install in 30 seconds

### Linux (One-liner)
```bash
curl -sSL https://raw.githubusercontent.com/4hmed1/Slap-pc-/main/install_linux.sh | bash
```

### Windows
1. **Option A — Standalone:** Download `SlapPC.exe` from [Releases](https://github.com/4hmed1/Slap-pc-/releases) and run it. No Python needed.
2. **Option B — Installer:** Download `install_windows.bat` and run it. Auto-installs Python + dependencies.

### Run from source
```bash
git clone https://github.com/4hmed1/Slap-pc-
cd Slap-pc-
pip install -r requirements.txt
python app/slappc.py
```

## Features

| Feature | SlapMac | SlapPC |
|---|---|---|
| Platform | Mac only | **Windows + Linux** |
| Price | $7 | **FREE** |
| Detection | Accelerometer | **Mic + Keyboard + Mouse** |
| Open source | No | **MIT** |
| Custom sounds | Coming soon | **✓ Roadmap v1.2** |

## How it works

1. **Install** — one command or one click
2. **It runs in your tray** — silent, no dock icon
3. **Slap your desk** — mic detects the bang
4. **Rage type** — 7 keys in 400ms triggers it
5. **Rage click** — 4 clicks in 500ms triggers it
6. **Your PC screams back** — with pain, rage, goat, or dramatic sounds

## System tray controls

Right-click the tray icon to:
- Switch sound packs (Pain, Rage, Goat, Dramatic)
- Toggle Rage Mode (louder + more dramatic)
- Adjust sensitivity, cooldown, and volume
- View slap stats
- Quit

## Sound packs

| Pack | Description |
|---|---|
| 😱 Pain | Classic ow and ouch reactions |
| 😤 Rage | Angry growls and screams |
| 🐐 Goat | Meme goat screams. Enough said. |
| 💀 Dramatic | Long suffering theatrical wails |

## Roadmap

- ✅ **v1.0.0** — Mic + keyboard + mouse detection, 4 sound packs, tray app, settings UI
- 🔄 **v1.1** — USB trigger mode
- 🔜 **v1.2** — Custom sound packs (add your own WAV files)
- 💭 **v1.3** — Mobile companion app (SlapPhone)

## FAQ

**Will I damage my PC?**
SlapPC is software. Your hands and your desk will take the damage, not your PC.

**Does it record audio?**
No. It processes mic input locally in real-time. Nothing is stored or sent.

**Does it work on Intel/AMD?**
Yes. Any Windows 10+ or Linux desktop with a mic.

**Is there a Mac version?**
No. Go buy SlapMac. We're filling the gap they left.

## License

MIT — see [LICENSE](LICENSE).

## Made by

MAX Digital Studio · Pakistan 🇵🇰
