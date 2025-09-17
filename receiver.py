from gpio_io import GPIOInterface
from protocol import ProtocolReceiver

gpio = GPIOInterface(data_pin=17, clk_pin=27)
gpio.set_input_mode()
receiver = ProtocolReceiver(gpio)

try:
    msg = receiver.receive_message(msb_first=True)
    print("Received message:", repr(msg))
finally:
    gpio.cleanup()