import smbus
import math
from config.config import I2C_BUS, BMI323_ADDR

class BMI323:
    def __init__(self):
        self.bus = smbus.SMBus(I2C_BUS)
        self.addr = BMI323_ADDR

        self.ACC_X_L = 0x0C
        self.ACC_Y_L = 0x0E
        self.ACC_Z_L = 0x10

    def read_raw(self, reg):
        low = self.bus.read_byte_data(self.addr, reg)
        high = self.bus.read_byte_data(self.addr, reg+1)
        val = (high << 8) | low

        if val > 32767:
            val -= 65536
        return val

    def read_accel(self):
        ax = self.read_raw(self.ACC_X_L)
        ay = self.read_raw(self.ACC_Y_L)
        az = self.read_raw(self.ACC_Z_L)

        scale = 16384.0
        return ax/scale, ay/scale, az/scale

    def magnitude(self, ax, ay, az):
        return math.sqrt(ax**2 + ay**2 + az**2)
