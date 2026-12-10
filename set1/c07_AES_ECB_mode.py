from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import base64

if __name__ == "__main__":
    key = b"YELLOW SUBMARINE"
    f = open("set1/7.txt", "r")
    bf = base64.b64decode(f.read())

    cipher = Cipher(algorithms.AES128(key), modes.ECB())
    decryptor = cipher.decryptor()
    print(decryptor.update(bf) + decryptor.finalize())