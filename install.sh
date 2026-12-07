#!/bin/bash
set -e

echo "Installing gnome-wayland-coordinate-grabber..."

# 依存関係
if command -v dnf &>/dev/null; then
  echo "Fedora detected - installing dependencies..."
  sudo dnf install -y python3-tkinter python3-gobject gtk3 2>/dev/null || true
elif command -v apt &>/dev/null; then
  echo "Ubuntu detected - installing dependencies..."
  sudo apt update && sudo apt install -y python3-tk python3-gi gir1.2-gtk-3.0
fi

# 本体をダウンロード
REPO="nukonuko/gnome-wayland-coordinate-grabber"
INSTALL_DIR="/usr/local/bin"

echo "Downloading get_coord2.py..."
sudo curl -fsSL https://raw.githubusercontent.com/${REPO}/main/get_coord2.py -o ${INSTALL_DIR}/gnome-wayland-coordinate-grabber
sudo curl -fsSL https://raw.githubusercontent.com/${REPO}/main/get_coord2.py -o ${INSTALL_DIR}/get_coord2
sudo chmod +x ${INSTALL_DIR}/gnome-wayland-coordinate-grabber
sudo chmod +x ${INSTALL_DIR}/get_coord2

echo ""
echo "✓ Installed!"
echo "Run: gnome-wayland-coordinate-grabber"
echo "  or: get_coord2"
echo ""
gnome-wayland-coordinate-grabber --help 2>&1 || echo "Try running it!"
