import esp
import machine

# Minimal boot: disable debug and let main.py run.
esp.osdebug(None)

# Minimal boot settings - adjust as needed.
try:
    rtc = machine.RTC()
except Exception:
    pass
