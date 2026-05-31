from time import sleep_ms


class I2cLcd:
    def __init__(self, i2c, addr, num_lines, num_columns):
        self.i2c = i2c
        self.addr = addr
        self.num_lines = num_lines
        self.num_columns = num_columns
        self.backlight_on = True
        self._init_lcd()

    def _write_byte(self, data):
        self.i2c.writeto(self.addr, bytearray([data]))

    def _pulse_enable(self, data):
        self._write_byte(data | 0x04)
        sleep_ms(1)
        self._write_byte(data & ~0x04)
        sleep_ms(1)

    def _write4bits(self, data):
        self._write_byte(data)
        self._pulse_enable(data)

    def _send(self, value, mode):
        high = value & 0xF0
        low = (value << 4) & 0xF0
        backlight = 0x08 if self.backlight_on else 0x00
        self._write4bits(high | mode | backlight)
        self._write4bits(low | mode | backlight)

    def command(self, value):
        self._send(value, 0)

    def write_char(self, value):
        self._send(value, 1)

    def _init_lcd(self):
        sleep_ms(50)
        self._write4bits(0x30)
        sleep_ms(5)
        self._write4bits(0x30)
        sleep_ms(5)
        self._write4bits(0x30)
        sleep_ms(1)
        self._write4bits(0x20)
        sleep_ms(1)

        self.command(0x28)
        self.command(0x08)
        self.clear()
        self.command(0x06)
        self.command(0x0C)

    def clear(self):
        self.command(0x01)
        sleep_ms(2)

    def home(self):
        self.command(0x02)
        sleep_ms(2)

    def move_to(self, col, row):
        row_offsets = [0x00, 0x40, 0x14, 0x54]
        if row >= self.num_lines:
            row = self.num_lines - 1
        self.command(0x80 | (col + row_offsets[row]))

    def putstr(self, text):
        for char in str(text):
            if char == '\n':
                continue
            self.write_char(ord(char))

    def backlight(self, value):
        self.backlight_on = bool(value)
        self._write_byte(0x08 if self.backlight_on else 0x00)