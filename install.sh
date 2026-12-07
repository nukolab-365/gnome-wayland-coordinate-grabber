#!/bin/bash
set -e
echo "Installing gnome-wayland-coordinate-grabber..."
if command -v dnf &>/dev/null; then
  echo "Fedora detected - installing dependencies..."
  sudo dnf install -y python3-tkinter python3-gobject 2>/dev/null || true
elif command -v apt &>/dev/null; then
  echo "Ubuntu detected..."
  sudo apt update && sudo apt install -y python3-tk python3-gi gir1.2-gtk-3.0 2>/dev/null || true
fi
REPO="nukolab-365/gnome-wayland-coordinate-grabber"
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
