# MicroPython starter

Files:
- `boot.py` — minimal startup
- `main.py` — connects to WiFi, syncs NTP, shows time on an I2C 16x2 LCD
- `i2c_lcd.py` — tiny driver for common PCF8574 LCD backpacks

Notes
- Install a compatible MicroPython firmware for ESP32/ESP32-S2/S3.
- If your 16x2 LCD has an I2C backpack, the defaults are `LCD_SDA_PIN=21`, `LCD_SCL_PIN=22`, and `LCD_I2C_ADDR=0x27`.
- Optional: create a local `config.py` beside `main.py` with `WIFI_SSID`, `WIFI_PASSWORD`, `UTC_OFFSET_SECONDS`, `LCD_SDA_PIN`, `LCD_SCL_PIN`, `LCD_I2C_ADDR`, `LCD_COLS`, and `LCD_ROWS`.

Example `config.py`:

```python
WIFI_SSID = 'your-wifi-name'
WIFI_PASSWORD = 'your-wifi-password'
UTC_OFFSET_SECONDS = 19800
LCD_SDA_PIN = 21
LCD_SCL_PIN = 22
LCD_I2C_ADDR = 0x27
LCD_COLS = 16
LCD_ROWS = 2
```
