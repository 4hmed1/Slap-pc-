"""Settings window — tkinter only."""
import tkinter as tk

import config as cfg_module


def open_settings(cfg):
    root = tk.Tk()
    root.title("SlapPC Settings")
    root.configure(bg="#0A0A0A")
    root.geometry("480x520")
    root.resizable(False, False)

    def label(parent, text, size=11, color="#F0F0F0", bold=False):
        font = ("Courier New", size, "bold" if bold else "normal")
        return tk.Label(parent, text=text, bg="#0A0A0A", fg=color, font=font)

    def section(parent, title):
        label(parent, title, size=10, color="#FF2D2D", bold=True).pack(anchor="w", pady=(16, 4))
        tk.Frame(parent, bg="#1E1E1E", height=1).pack(fill="x")

    main = tk.Frame(root, bg="#0A0A0A", padx=24, pady=20)
    main.pack(fill="both", expand=True)
    label(main, "👋 SLAPPC SETTINGS", size=14, bold=True).pack(anchor="w", pady=(0, 4))

    section(main, "DETECTION MODES")
    vars_ = {}
    for key, text in [
        ("mode_mic", "🎙️  Microphone slap detection"),
        ("mode_keyboard", "⌨️  Rage typing detection"),
        ("mode_mouse", "🖱️  Rage click detection"),
    ]:
        value = tk.BooleanVar(value=cfg.get(key, True))
        vars_[key] = value
        tk.Checkbutton(
            main,
            text=text,
            variable=value,
            bg="#0A0A0A",
            fg="#F0F0F0",
            selectcolor="#1A1A1A",
            activebackground="#0A0A0A",
            activeforeground="#F0F0F0",
            font=("Courier New", 10),
        ).pack(anchor="w", pady=2)

    section(main, "SENSITIVITY")
    sens_frame = tk.Frame(main, bg="#0A0A0A")
    sens_frame.pack(fill="x")
    label(sens_frame, "Butterfly landing", size=9, color="#666").pack(side="left")
    label(sens_frame, "Full commitment", size=9, color="#666").pack(side="right")
    sens_var = tk.IntVar(value=cfg.get("sensitivity", 6))
    tk.Scale(
        main,
        from_=1,
        to=10,
        orient="horizontal",
        variable=sens_var,
        bg="#0A0A0A",
        fg="#F0F0F0",
        troughcolor="#1A1A1A",
        highlightthickness=0,
        length=430,
    ).pack(fill="x")

    section(main, "COOLDOWN")
    cool_var = tk.DoubleVar(value=cfg.get("cooldown", 1.2))
    tk.Scale(
        main,
        from_=0.3,
        to=5.0,
        resolution=0.1,
        orient="horizontal",
        variable=cool_var,
        bg="#0A0A0A",
        fg="#F0F0F0",
        troughcolor="#1A1A1A",
        highlightthickness=0,
        length=430,
    ).pack(fill="x")

    section(main, "VOLUME")
    vol_var = tk.DoubleVar(value=cfg.get("volume", 1.0))
    tk.Scale(
        main,
        from_=0.0,
        to=1.0,
        resolution=0.05,
        orient="horizontal",
        variable=vol_var,
        bg="#0A0A0A",
        fg="#F0F0F0",
        troughcolor="#1A1A1A",
        highlightthickness=0,
        length=430,
    ).pack(fill="x")

    section(main, "RAGE MODE")
    rage_var = tk.BooleanVar(value=cfg.get("rage_mode", False))
    tk.Checkbutton(
        main,
        text="😤  Enable rage mode (LOUDER + more dramatic sounds)",
        variable=rage_var,
        bg="#0A0A0A",
        fg="#F0F0F0",
        selectcolor="#1A1A1A",
        activebackground="#0A0A0A",
        activeforeground="#F0F0F0",
        font=("Courier New", 10),
    ).pack(anchor="w", pady=2)

    section(main, "STATS")
    label(main, f"Total slaps: {cfg.get('slap_count_total', 0)}", size=10, color="#FFD600").pack(anchor="w")

    def save_and_close():
        cfg["sensitivity"] = sens_var.get()
        cfg["cooldown"] = round(cool_var.get(), 1)
        cfg["volume"] = round(vol_var.get(), 2)
        cfg["rage_mode"] = rage_var.get()
        for key, var in vars_.items():
            cfg[key] = var.get()
        cfg_module.save(cfg)
        root.destroy()

    tk.Button(
        main,
        text="SAVE & CLOSE",
        command=save_and_close,
        bg="#FF2D2D",
        fg="white",
        font=("Courier New", 11, "bold"),
        relief="flat",
        padx=20,
        pady=8,
        activebackground="#CC0000",
        activeforeground="white",
        cursor="hand2",
    ).pack(pady=(20, 0))
    root.mainloop()
