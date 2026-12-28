# 🧠 CyberDeck Pi5 — OLED System Monitor Setup

This guide walks you through installing all necessary software and libraries to run a Python script that displays system metrics (IP, CPU, RAM, Temp) on a 0.96" I2C OLED display using your Raspberry Pi 5.

---

## 🛠️ Step 1: Enable I2C on Raspberry Pi

```bash
sudo raspi-config
# Navigate to: Interface Options → I2C → Yes
sudo reboot
```

---

## 📦 Step 2: Update and Install Dependencies

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3-pip python3-venv python3-pil python3-smbus i2c-tools -y
```

---

## 📚 Step 3: Install Required Python Libraries

Raspberry Pi OS Bookworm and later blocks `pip install` outside a virtual environment, so create one first:

```bash
cd ~
python3 -m venv env --system-site-packages
source env/bin/activate
pip install adafruit-blinka adafruit-circuitpython-ssd1306 psutil pillow
```

Run `source ~/env/bin/activate` again in every new terminal before running the script.

---

## 🔍 Step 4: (Optional) Confirm OLED Connection

```bash
i2cdetect -y 1
# Should show device address like 3c if OLED is connected
```

---

## 💾 Step 5: Get the Script

The script is in this repository at [`files/oled_display.py`](oled_display.py). Copy it to your Pi's home folder, for example:

```bash
git clone https://github.com/jayInnovates/cyberdeck-pi5-rugged.git
cp cyberdeck-pi5-rugged/files/oled_display.py ~/oled_display.py
```

It reads the IP address, CPU load, RAM use and CPU temperature, and refreshes the 128×64 OLED every 2 seconds.

---

## 🚀 Step 6: Run the Script

```bash
source ~/env/bin/activate
python oled_display.py
```

---

## 🔁 Step 7 (Optional): Start the Monitor at Boot

Create a systemd service, replacing `<user>` with your username:

```bash
sudo nano /etc/systemd/system/oled-monitor.service
```

```ini
[Unit]
Description=Cyberdeck OLED system monitor
After=network-online.target

[Service]
User=<user>
ExecStart=/home/<user>/env/bin/python /home/<user>/oled_display.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Then enable and start it:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now oled-monitor.service
```
