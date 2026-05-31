import machine
import network
import ntptime
import time

try:
    import config
except ImportError:
    config = None

from i2c_lcd import I2cLcd


def get_setting(name, default):
    if config and hasattr(config, name):
        return getattr(config, name)
    return default


SSID = get_setting('WIFI_SSID', 'YOUR_SSID')
PASSWORD = get_setting('WIFI_PASSWORD', 'YOUR_PASSWORD')
UTC_OFFSET_SECONDS = get_setting('UTC_OFFSET_SECONDS', 0)
CONNECT_TIMEOUT_SECONDS = get_setting('WIFI_CONNECT_TIMEOUT_SECONDS', 20)
LCD_SDA_PIN = get_setting('LCD_SDA_PIN', 21)
LCD_SCL_PIN = get_setting('LCD_SCL_PIN', 22)
LCD_I2C_ADDR = get_setting('LCD_I2C_ADDR', 0x27)
LCD_COLS = get_setting('LCD_COLS', 16)
LCD_ROWS = get_setting('LCD_ROWS', 2)


lcd = None


def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if wlan.isconnected():
        return wlan

    print('connecting to network...')
    wlan.connect(SSID, PASSWORD)

    start = time.time()
    while not wlan.isconnected():
        time.sleep(0.5)
        if time.time() - start > CONNECT_TIMEOUT_SECONDS:
            print('failed to connect')
            return None

    print('network config:', wlan.ifconfig())
    return wlan


def sync_clock():
    try:
        ntptime.settime()
        epoch = time.time() + UTC_OFFSET_SECONDS
        tm = time.localtime(epoch)
        print('Time:', tm)
    except Exception as exc:
        print('NTP sync failed:', exc)


def format_time(epoch):
    tm = time.localtime(epoch)
    return '{:02d}:{:02d}:{:02d}'.format(tm[3], tm[4], tm[5])


def init_lcd():
    try:
        i2c = machine.I2C(
            sda=machine.Pin(LCD_SDA_PIN),
            scl=machine.Pin(LCD_SCL_PIN),
            freq=400000,
        )
        global lcd
        lcd = I2cLcd(i2c, LCD_I2C_ADDR, LCD_ROWS, LCD_COLS)
        lcd.clear()
        lcd.putstr('Bhondu')
        print('LCD ready at address', hex(LCD_I2C_ADDR))
    except Exception as exc:
        print('LCD init skipped or failed:', exc)


def show_status(line1, line2=''):
    print(line1)
    if line2:
        print(line2)
    if not lcd:
        return

    lcd.clear()
    lcd.move_to(0, 0)
    lcd.putstr(line1[:LCD_COLS])
    if LCD_ROWS > 1 and line2:
        lcd.move_to(0, 1)
        lcd.putstr(line2[:LCD_COLS])


wifi = connect_wifi()
if wifi:
    sync_clock()

init_lcd()

if wifi and lcd:
    show_status('WiFi connected', 'Reading time...')

while True:
    if wifi:
        epoch = time.time() + UTC_OFFSET_SECONDS
        show_status('Bhondu', format_time(epoch))
    time.sleep(1)
