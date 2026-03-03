import base64
from itertools import cycle

data = base64.b64decode("Ax8VCB4HEAAGDDMEBRERPhENAh8DLQQcEQERMAgaBjERAhwEGgADHA==")
key = b"estoesunaclaveparacifrar"

plaintext = bytes([a ^ b for a, b in zip(data, cycle(key))])

print(plaintext.decode("utf-8", errors="ignore"))