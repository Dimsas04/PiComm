from gpio_io import GPIOInterface
from protocol import ProtocolSender

gpio = GPIOInterface(data_pin=17, clk_pin=27)
sender = ProtocolSender(gpio)

try:
    sender.send_string("HELLO\n")
    print("Done.")
finally:
    gpio.cleanup()
