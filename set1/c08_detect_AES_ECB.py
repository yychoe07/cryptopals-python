from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from utils import hex_to_bytes

if __name__ == "__main__":
    f = open("set1/8.txt", "r")
    hf = hex_to_bytes(f.read())

    key = b"YELLOW SUBMARINE"

    print(hf)