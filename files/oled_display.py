import board
import busio
import adafruit_ssd1306
import socket
import psutil
import time
from PIL import Image, ImageDraw, ImageFont

# I2C setup
i2c = busio.I2C(board.SCL, board.SDA)

# OLED display setup (128x64)
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c)

# Clear display
oled.fill(0)
oled.show()

# Image setup
image = Image.new("1", (oled.width, oled.height))
draw = ImageDraw.Draw(image)

# Font
font = ImageFont.load_default()

def get_ip_address():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
    except:
        ip = "No IP"
    return ip

def get_cpu_temp():
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            temp = f.read()
        return round(int(temp) / 1000, 1)
    except:
        return 0

while True:
    # Clear screen
    draw.rectangle((0, 0, oled.width, oled.height), outline=0, fill=0)

    # Fetch system info
    ip = get_ip_address()
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    temp = get_cpu_temp()

    # Draw text
    draw.text((0, 0), f"IP: {ip}", font=font, fill=255)
    draw.text((0, 16), f"CPU: {cpu}%", font=font, fill=255)
    draw.text((0, 32), f"RAM: {ram}%", font=font, fill=255)
    draw.text((0, 48), f"TEMP: {temp}C", font=font, fill=255)

    # Display image
    oled.image(image)
    oled.show()

    time.sleep(2)