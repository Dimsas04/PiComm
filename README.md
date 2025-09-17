This project implements a custom physical-layer communication protocol over Raspberry Pi GPIO pins.
It provides both sender and receiver implementations with built-in encryption (Feistel cipher) and checksum validation to ensure data integrity.

**Features**
1) Integrated 4 Round Feistel Cipher 
2) Integrated Xor Checksum

**Hardware Setup**
1) Raspberry Pi (tested on Raspberry Pi Models 3 and 4 with Raspberry Pi OS installed)
2) Two GPIO Pins used, one for CLK (27 by default) and one for DATA (17 by default)

Use two Pi's, one as sender and one as reciever

Connections:
Sender Data Pin -> Receiver Data Pin
Sender CLK Pin -> Receiver Data Pin

Have Fun!!