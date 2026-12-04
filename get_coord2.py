import tkinter as tk
import sys

# Windowsで表示倍率(DPI)による座標ずれを防ぐ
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
        self.root.attributes("-alpha", 0.8)  # 見やすい不透明度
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

        # イベントのバインド
        self.root.bind("<Button-1>", self.on_click)
        self.root.bind("<Escape>", self.on_escape)
        self.root.protocol("WM_DELETE_WINDOW", self.on_escape)

        # Escキーを受け取れるようにフォーカスを要求
        self.root.after(100, self.focus_window)

        # ポインタ追従を定期更新（Motionイベントに頼らない）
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
        # クリックしてもウィンドウは閉じず、座標を出力し続ける
        print(f"[連続取得] 座標: X = {event.x_root}, Y = {event.y_root}")

    def on_escape(self, event=None):
        if not self.running:
            return
        self.running = False
        print("\n座標測定ツールを終了します。")
        self.root.destroy()


if __name__ == "__main__":
    print("=" * 55)
    print(" 連続測定モード：ポインタ周辺の座標取得ツール")
    print(" ・クリックするたびに座標がターミナルに出力されます。")
    print(" ・終了するにはキーボードの 【 Escキー 】 を押してください。")
    print("=" * 55)
    ClickCoordinateGrabber()
