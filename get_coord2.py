#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3
import tkinter as tk
import sys

# Prevent coordinate misalignment due to display scaling (DPI) on Windows
if sys.platform == "win32":
    import ctypes
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass

class ClickCoordinateGrabber:
    def __init__(self):
        self.size = 24
        self.running = True

        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.8)  # Semi-transparent for visibility
        self.root.geometry(f"{self.size}x{self.size}+0+0")

        self.canvas = tk.Canvas(
            self.root, width=self.size, height=self.size,
            highlightthickness=0, bg="white"
        )
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_oval(
            1, 1, self.size - 1, self.size - 1,
            fill="#ff0000", outline="#800000", width=2
        )

        # Bind events
        self.root.bind("<Button-1>", self.on_click)
        self.root.bind("<Escape>", self.on_escape)
        self.root.protocol("WM_DELETE_WINDOW", self.on_escape)

        # Request focus to receive Esc key events
        self.root.after(100, self.focus_window)

        # Periodically update pointer following (not relying on Motion events)
        self.follow_pointer()
        self.root.mainloop()

    def focus_window(self):
        self.root.focus_force()
        self.canvas.focus_set()

    def follow_pointer(self):
        if not self.running:
            return
        x = self.root.winfo_pointerx() - self.size // 2
        y = self.root.winfo_pointery() - self.size // 2
        self.root.geometry(f"+{x}+{y}")
        self.root.after(15, self.follow_pointer)

    def on_click(self, event):
        # Keep window open on click and continue outputting coordinates
        print(f"Cursor: X={event.x_root}, Y={event.y_root}")

    def on_escape(self, event=None):
        if not self.running:
            return
        self.running = False
        print("\nExiting coordinate measurement tool.")
        self.root.destroy()

if __name__ == "__main__":
    print("=" * 55)
    print(" Continuous measurement mode: Pointer coordinate grabber")
    print(" - Coordinates are printed to terminal on each click.")
    print(" - Press [Esc] to exit.")
    print("=" * 55)
    ClickCoordinateGrabber()
