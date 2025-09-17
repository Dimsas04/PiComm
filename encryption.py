KEYS = [0x3, 0x7, 0xC, 0xA]

def F(half: int, key: int) -> int:
    val = (half ^ key) & 0xF
    return ((val << 1) | (val >> 3)) & 0xF

def feistel_encrypt(byte: int, keys: list[int] = KEYS) -> int:
    left, right = (byte >> 4) & 0xF, byte & 0xF
    for i in range(4):
        left, right = right, left ^ F(right, keys[i])
    return (left << 4) | right

def feistel_decrypt(byte: int, keys: list[int] = KEYS) -> int:
    left, right = (byte >> 4) & 0xF, byte & 0xF
    for i in reversed(range(4)):
        left, right = right ^ F(left, keys[i]), left
    return (left << 4) | right

def update_checksum(checksum: int, byte: int) -> int:
    return checksum ^ byte
