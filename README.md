# get_coord2.py
Ubuntu / Fedora GNOME Waylandで動く pyautogui用 座標取得ツール
Red dot coordinate grabber that actually works on Ubuntu/Fedora GNOME Wayland

## 使い方 / Usage
  python3 get_coord2.py

- 赤丸がマウスに付いてくる / Red dot follows cursor
- クリックで座標取得 / Click to get coordinates
- Escで終了 / Press Esc to quit

## なぜ必要？ / Why?
- slurpはGNOMEで動かない / slurp doesn't work on GNOME
- xdotoolはWaylandで動かない / xdotool doesn't work on Wayland
- これはPython標準のtkinterだけで動く / Works with standard tkinter only

## 動作確認 / Tested
- Fedora 45 / GNOME Wayland / 1920x1080 100%
- Corner test: (0,0) -> (1919,0) -> (1919,1079) -> (0,1079) Perfect
- Ubuntu 22.04+ GNOME Waylandでも動作 / Also works on Ubuntu

## For pyautogui users
Terminal output: [連続取得] X = 123, Y = 456
Use it: pyautogui.click(123, 456)

## License MIT
