# gnome-wayland-coordinate-grabber

Ubuntu / Fedora GNOME Waylandで動く pyautogui用 座標取得ツール

## なぜ必要？
- slurpはGNOMEで動かない
- xdotoolはWaylandで動かない
- これはPython標準のtkinterだけで動く

## 動作確認
- Fedora 45 / GNOME Wayland / 1920x1080 100%
- コーナーテスト: (0,0) -> (1919,0) -> (1919,1079) -> (0,1079) 完璧
- Ubuntu 22.04+ GNOME Waylandでも動作

## インストール
```bash
curl -fsSL https://raw.githubusercontent.com/nukolab-365/gnome-wayland-coordinate-grabber/main/install.sh | bash
gnome-wayland-coordinate-grabber
