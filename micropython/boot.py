import machine
import esp

# Minimal boot: disable debug and let main.py run
esp.osdebug(None)
import machine

# Minimal boot settings — adjust as needed
try:
    rtc = machine.RTC()
except Exception:
    pass
