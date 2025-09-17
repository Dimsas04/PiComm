class ProtocolError(Exception):
    pass

class ChecksumError(ProtocolError):
    pass
