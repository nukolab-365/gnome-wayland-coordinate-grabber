# gnome-wayland-coordinate-grabber

Get global cursor position + monitor height on Wayland via xdg-desktop-portal (ScreenCast Metadata).

## Usage
`python3 get_coord2.py` -> `x: 1234 y: 567 (monitor: DP-1, 1920x1080)`

## Tested on
- Fedora Linux 45 (portal 1.21.0) - works
- Ubuntu LTS (exact version forgotten, but recent LTS, xdg-desktop-portal >=1.14 - works)
- Debian 12 bookworm+ (portal 1.14.5+) - should work

## Test result
Top-left: X=0, Y=0
Top-right: X=1919, Y=0
Bottom-right: X=1919, Y=1079
Bottom-left: X=0, Y=1079
