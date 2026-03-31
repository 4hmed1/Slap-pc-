"""First-run onboarding screen."""
import tkinter as tk


def run_onboarding(cfg, on_complete):
    root = tk.Tk()
    root.title("Welcome to SlapPC")
    root.configure(bg="#080808")
    root.geometry("560x480")
    root.resizable(False, False)

    step = [0]
    steps = [
        {
            "emoji": "👋",
            "title": "WELCOME TO SLAPPC",
            "body": "Your PC has feelings now.\nSlap your desk. It screams back.\nThat's it. That's the app.",
            "btn": "GET STARTED →",
        },
        {
            "emoji": "🎙️",
            "title": "GRANT MIC ACCESS",
            "body": "SlapPC listens through your microphone\nto detect desk slaps and loud bangs.\nYour audio is NEVER recorded or sent anywhere.",
            "btn": "ALLOW MIC & CONTINUE →",
        },
        {
            "emoji": "👊",
            "title": "TEST YOUR SLAP",
            "body": "SLAP YOUR DESK NOW.\n\nIf SlapPC detects it, you're ready.\n(Or click the button below to test manually)",
            "btn": "I SLAPPED IT →",
        },
        {
            "emoji": "✅",
            "title": "YOU'RE ALL SET",
            "body": "SlapPC is now running in your system tray.\nRight-click the tray icon to change settings.\n\nNow go slam something.",
            "btn": "LET'S GO 👋",
        },
    ]

    emoji_label = tk.Label(root, text="", bg="#080808", fg="#FF2D2D", font=("Arial", 72))
    emoji_label.pack(pady=(40, 10))
    title_label = tk.Label(root, text="", bg="#080808", fg="#F0F0F0", font=("Courier New", 18, "bold"))
    title_label.pack(pady=(0, 16))
    body_label = tk.Label(root, text="", bg="#080808", fg="#888888", font=("Courier New", 11), justify="center")
    body_label.pack(pady=(0, 32))

    dots_frame = tk.Frame(root, bg="#080808")
    dots_frame.pack()
    dots = []
    for i in range(len(steps)):
        dot = tk.Label(dots_frame, text="●", bg="#080808", fg="#FF2D2D" if i == 0 else "#333333", font=("Arial", 10))
        dot.pack(side="left", padx=4)
        dots.append(dot)

    def update_dots(current):
        for i, dot in enumerate(dots):
            dot.configure(fg="#FF2D2D" if i == current else "#333333")

    button = tk.Button(
        root,
        text="",
        bg="#FF2D2D",
        fg="white",
        font=("Courier New", 12, "bold"),
        relief="flat",
        padx=24,
        pady=12,
        cursor="hand2",
        activebackground="#CC0000",
        activeforeground="white",
    )
    button.pack(pady=24)

    def show_step(i):
        current = steps[i]
        emoji_label.configure(text=current["emoji"])
        title_label.configure(text=current["title"])
        body_label.configure(text=current["body"])
        button.configure(text=current["btn"])
        update_dots(i)

    def next_step():
        step[0] += 1
        if step[0] >= len(steps):
            cfg["first_run"] = False
            import config

            config.save(cfg)
            root.destroy()
            on_complete()
        else:
            show_step(step[0])

    button.configure(command=next_step)
    show_step(0)
    root.mainloop()
