from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from utils import hex_to_bytes, fixed_xor

if __name__ == "__main__":
    f = open("set1/8.txt", "r")
    lines = f.read().splitlines()


    for line in lines:
        print("------")
        print(hex_to_bytes(line))

    key = b"YELLOW SUBMARINE"
    found_ECB = None

    cipher = Cipher(algorithms.AES128(key), modes.ECB())
    decryptor = cipher.decryptor()

    repeats = {}

    for line in lines:
        bline = hex_to_bytes(line)
        seen = {}
        for i in range(0, len(line), 16):
            block = line[i: i+16]
            seen[block] = seen.get(block, 0) + 1
        seennum = sorted(list(seen.values()))
        num = seennum[-1]
        repeats[bline] = num

    repeats_sorted = dict(sorted(repeats.items(), key=lambda item: item[1], reverse=True))

    pair = next(iter(repeats.items()))
    print(pair)


    
