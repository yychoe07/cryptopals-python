from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from utils import hex_to_bytes

if __name__ == "__main__":
    f = open("set1/8.txt", "r")
    hf = hex_to_bytes(f.read())

    key = b"YELLOW SUBMARINE"
    found_ECB = None

    cipher = Cipher(algorithms.AES128(key), modes.ECB())
    decryptor = cipher.decryptor()

    for i in range(len(hf), 16):
        c = hf[i:i+16]
        m1 = str(decryptor.update(c) + decryptor.finalize())
        m2 = str(decryptor.update(c) + decryptor.finalize())

        if (m1 == m2):
            found_ECB = c

    print(found_ECB)