import network
import time
import ntptime
import machine

# Replace with your credentials
SSID = 'YOUR_SSID'
PASSWORD = 'YOUR_PASSWORD'

def connect():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print('connecting to network...')
        wlan.connect(SSID, PASSWORD)
        start = time.time()
        while not wlan.isconnected():
            time.sleep(0.5)
            if time.time() - start > 20:
                print('failed to connect')
                return False
    print('network config:', wlan.ifconfig())
    return True

if connect():
    try:
        ntptime.settime()
        tm = time.localtime()
        print('Time:', tm)
    except Exception as e:
        print('NTP sync failed:', e)

# Example: initialize SPI and (optionally) an ST7789 display
# You will need an st7789 driver uploaded to the device or on the firmware
try:
    import machine
    spi = machine.SPI(1, baudrate=40000000, sck=machine.Pin(18), mosi=machine.Pin(23))
    # from st7789 import ST7789
    # display = ST7789(spi, 240, 240, cs=machine.Pin(5), dc=machine.Pin(16), reset=machine.Pin(17))
    # display.init()
    # display.fill(0)
    # display.text('Bhondu', 10, 10, color=0xFFFF)
except Exception as e:
    print('Display init skipped or failed:', e)
