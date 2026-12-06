from utils import hamming, find_char_xor, repeated_encrypt
import base64

if __name__ == "__main__":
    test1 = "this is a test"
    test2 = "wokka wokka!!!"

    print(hamming(test1.encode(), test2.encode()))

    f = open("set1/6.txt", "r")
    bf = base64.b64decode(f.read())

    KEYSIZE = None
    keys = [None, None, None]
    H_DIST = float("inf")

    for i in range(2, 256):
        s1 = bf[0: i+1]
        s2 = bf[i+1 : 2*i+2]
        h_dist = hamming(s1, s2)/i
        if H_DIST == None:
            H_DIST = h_dist
        elif (h_dist < H_DIST):
            KEYSIZE = i
            H_DIST = h_dist

    print(KEYSIZE, H_DIST)

    #Keysize 4

    #break into blocks
    k_blocks = []

    for i in range(0, len(bf), KEYSIZE):
        k_blocks.append(bf[i: i+KEYSIZE])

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

    print(keya)

    key = "".join(keya).encode()


    m = repeated_encrypt(bf, key)

    print(m)



