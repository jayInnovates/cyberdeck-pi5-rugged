# 🧠 CyberDeck Pi5 — Raspberry Pi OS Installation Guide

This guide will walk you through installing Raspberry Pi OS on your CyberDeck Pi5 from scratch, making it ready for your OLED monitor, networking tools, and custom scripts.

---

## 🖥️ What You’ll Need

- Raspberry Pi 5 board
- MicroSD card (16GB or more, Class 10 or better)
- Raspberry Pi 27W USB-C Power Supply
- Micro-HDMI cable and monitor (for initial setup)
- USB keyboard and mouse
- Optional: Raspberry Pi touch display
- Internet access (Wi-Fi or Ethernet)
- A separate computer for flashing the OS

---

## 🧰 Step 1: Download Raspberry Pi Imager

Get the official tool here:

📥 [https://www.raspberrypi.com/software/](https://www.raspberrypi.com/software/)

Install the tool on your PC or Mac.

---

## 🧾 Step 2: Flash Raspberry Pi OS

1. Open **Raspberry Pi Imager**.
2. Click **“Choose Device”** → select **Raspberry Pi 5**.
3. Click **“Choose OS”** → select **“Raspberry Pi OS (64-bit)”** (recommended for the Pi 5), or **“Raspberry Pi OS Lite (64-bit)”** if you want terminal-only.
4. Click **“Choose Storage”** → select your MicroSD card.
5. In the OS customisation settings (before writing):
    - Set a hostname (e.g., `cyberdeck`)
    - Set a username and password
    - Configure Wi-Fi (SSID + password)
    - Set locale (timezone, keyboard layout)
    - Enable SSH
6. Click **“Write”** → wait for flashing to complete.
7. Insert the MicroSD into your Raspberry Pi 5.

---

## ⚙️ Step 3: First Boot & Updates

1. Connect your Pi to a monitor, keyboard, and power.
2. Log in with the username and password you set in Imager.
3. Open Terminal and run:

```bash
sudo apt update && sudo apt full-upgrade -y
sudo reboot
```

---

## 🌐 Step 4: Verify Internet & SSH

If headless, SSH into your Pi (get its IP from your router):

```bash
ssh <your_username>@<your_pi_ip>
```

---

## 📁 Step 5: File System Config (Optional)

Current Raspberry Pi OS expands the filesystem automatically on first boot. If you need to do it manually:

```bash
sudo raspi-config
# Choose "Advanced Options" → "Expand Filesystem"
```

---

## 🧪 Step 6: Enable I2C for OLED (Important!)

```bash
sudo raspi-config
# Interface Options → I2C → Enable → Reboot
```

Next: set up the OLED system monitor with [Oled-installation.md](Oled-installation.md).
