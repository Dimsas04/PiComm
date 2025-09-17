from gpio_io import GPIOInterface
from encryption import *
from exceptions import ChecksumError

class ProtocolReceiver:
    def __init__(self, gpio: GPIOInterface):
        self.gpio = gpio
        self.checksum = 0

    def read_byte(self, msb_first: bool = True) -> int:
        value = 0
        for i in range(8):
            while self.gpio.read_clk() == 0:
                pass
            bit = self.gpio.read_data()
            if msb_first:
                value = (value << 1) | (bit & 1)
            else:
                value |= ((bit & 1) << i)
            while self.gpio.read_clk() == 1:
                pass
        return value

    def receive_message(self, msb_first: bool = True) -> str:
        self.checksum = 0

        # Read and decrypt message length
        raw_len = self.read_byte(msb_first)
        self.checksum = update_checksum(self.checksum, raw_len)
        length = feistel_decrypt(raw_len)
        
        print(f"Raw length byte read: 0x{raw_len:02X} ({raw_len})")
        print(f"Decrypted length: {length}")

        # Read encrypted payload
        message_bytes = []
        for _ in range(length):
            raw_b = self.read_byte(msb_first)
            self.checksum = update_checksum(self.checksum, raw_b)
            dec_b = feistel_decrypt(raw_b)
            print(f"[{_}] raw=0x{raw_b:02X} decrypted=0x{dec_b:02X} ({dec_b})")
            message_bytes.append(dec_b)

        # Verify checksum
        verify = self.read_byte(msb_first)
        if self.checksum != verify:
            raise ChecksumError(
                f"Checksum mismatch: expected {self.checksum}, got {verify}"
            )

        # Decode into UTF-8 string
        return bytes(message_bytes).decode("utf-8", errors="replace")


class ProtocolSender:
    def __init__(self, gpio: GPIOInterface):
        self.gpio = gpio
        self.checksum = 0

    def send_byte(self, byte: int):
        for i in range(8):
            self.gpio.send_bit((byte >> (7 - i)) & 1)

    def send_encrypted_byte(self, byte: int):
        enc = feistel_encrypt(byte)
        print(f"[SEND] plain=0x{byte:02X} enc=0x{enc:02X} ({chr(byte) if 32 <= byte <= 126 else '.'})")
        self.checksum = update_checksum(self.checksum, enc)
        self.send_byte(enc)

    def send_string(self, s: str):
        self.send_encrypted_byte(len(s))
        for ch in s:
            self.send_encrypted_byte(ord(ch))
        self.send_byte(self.checksum)
