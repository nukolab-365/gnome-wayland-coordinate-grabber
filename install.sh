#!/bin/bash
set -e
echo "Installing gnome-wayland-coordinate-grabber..."
if command -v dnf &>/dev/null; then
  sudo dnf install -y python3-tkinter python3-gobject 2>/dev/null || true
fi
REPO="nukolab-365/gnome-wayland-coordinate-grabber"
INSTALL_DIR="/usr/local/bin"
TMPFILE="/tmp/get_coord2.py"
curl -fsSL https://raw.githubusercontent.com/${REPO}/main/get_coord2.py -o $TMPFILE
echo '#!/usr/bin/env python3' | sudo tee ${INSTALL_DIR}/gnome-wayland-coordinate-grabber > /dev/null
sudo cat $TMPFILE | sudo tee -a ${INSTALL_DIR}/gnome-wayland-coordinate-grabber > /dev/null
sudo chmod +x ${INSTALL_DIR}/gnome-wayland-coordinate-grabber
echo '#!/usr/bin/env python3' | sudo tee ${INSTALL_DIR}/get_coord2 > /dev/null
sudo cat $TMPFILE | sudo tee -a ${INSTALL_DIR}/get_coord2 > /dev/null
sudo chmod +x ${INSTALL_DIR}/get_coord2
rm -f $TMPFILE
echo "Installed! Run: gnome-wayland-coordinate-grabber"
