# Hardware & Wiring (Bhondu companion)

Minimal BOM
- ESP32 dev board (ESP32-WROOM-32 WiFi; prefer ESP32-S2/S3 if you need native USB HID)
- SPI LCD: ST7789 or GC9A01 (round)
- 4x tactile buttons or 1x rotary encoder
- Optional: microSD card breakout (for storing images)
- Wires, headers, USB cable, optional LiPo + charger

Example SPI wiring (adjust pins in software):
- TFT SCK  -> GPIO18 (SCLK)
- TFT MOSI -> GPIO23 (MOSI)
- TFT CS   -> GPIO5  (CS)
- TFT DC   -> GPIO16 (DC)
- TFT RST  -> GPIO17 (RST)
- TFT BL   -> GPIO4  (Backlight, optional)
- GND      -> GND
- VCC      -> 3.3V

Buttons:
- Button A -> GPIO0 (with pull-up to 3.3V, press-to-ground)
- Button B -> GPIO35 (input-only; use suitable pins)

Notes
- These are example pins used by many `TFT_eSPI` configs. You can change them in the library config or in code.
- If you plan to use USB HID, choose an `ESP32-S2` or `ESP32-S3` board with native USB. Otherwise use BLE HID or a PC bridge.
