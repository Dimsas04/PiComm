import RPi.GPIO as GPIO
import time

class GPIOInterface:
    def __init__(self, data_pin: int = 17, clk_pin: int = 27, timeout: float = 0.4):
        self.data_pin = data_pin
        self.clk_pin = clk_pin
        self.timeout = timeout
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.data_pin, GPIO.OUT)
        GPIO.setup(self.clk_pin, GPIO.OUT)

    def send_bit(self, bit: int):
        GPIO.output(self.data_pin, bit)
        time.sleep(self.timeout)
        GPIO.output(self.clk_pin, 1)
        time.sleep(self.timeout)
        GPIO.output(self.clk_pin, 0)
        time.sleep(self.timeout)
        
    def set_input_mode(self):
        GPIO.setup(self.data_pin, GPIO.IN)
        GPIO.setup(self.clk_pin, GPIO.IN)

    def read_data(self) -> int:
        return GPIO.input(self.data_pin)

    def read_clk(self) -> int:
        return GPIO.input(self.clk_pin)

    def cleanup(self):
        GPIO.cleanup()

    def cleanup(self):
        GPIO.cleanup()
