from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from utils import hex_to_bytes, find_char_xor, repeated_encrypt

if __name__ == "__main__":
    f = open("set1/8.txt", "r")
    lines = f.read().splitlines()

    repeats = {}


    for line in lines:
        bline = hex_to_bytes(line)
        seen = {}
        for i in range(0, len(line), 16):
            block = bline[i: i+16]
            seen[block] = seen.get(block, 0) + 1

        seennum = sorted(list(seen.values()))
        num = seennum[-1]
        repeats[bline] = num

    repeats_sorted = dict(sorted(repeats.items(), key=lambda item: item[1], reverse=True)[:3])

    print(repeats_sorted)

    c = pair[0]



    KEYSIZE = 16
    
    #break into blocks
    k_blocks = []

    for i in range(0, len(c), KEYSIZE):
        k_blocks.append(c[i: i+KEYSIZE])

    #transpose

    t_blocks = []

    for i in range(KEYSIZE):
        t = []
        for block in k_blocks:
            t.append(block[i:i+1])
        t_blocks.append(b"".join(t))

    keya = []

    for t in t_blocks:
        keya.append(find_char_xor(t))


    key = b"".join(keya)


    m = repeated_encrypt(c, key)

    print(key)
    print(m)


    '''
    cipher = Cipher(algorithms.AES128(key), modes.ECB())
    decryptor = cipher.decryptor()
    m = decryptor.update(c) + decryptor.finalize()

    print(m)
    '''



    
