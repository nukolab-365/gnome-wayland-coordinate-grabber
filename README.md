# gnome-wayland-coordinate-grabber

Red dot coordinate grabber that actually works on Ubuntu/Fedora GNOME Wayland

## Why needed?
- `slurp` doesn't work on GNOME
- `xdotool` doesn't work on Wayland
- This works with standard `tkinter` only

## Tested
- Fedora 45 / GNOME Wayland / 1920x1080 100%
- Corner test: (0,0) -> (1919,0) -> (1919,1079) -> (0,1079) Perfect
- Ubuntu 22.04+ GNOME Wayland

## Install (one-liner)
```bash
curl -fsSL https://raw.githubusercontent.com/nukolab-365/gnome-wayland-coordinate-grabber/main/install.sh | bash
gnome-wayland-coordinate-grabber
