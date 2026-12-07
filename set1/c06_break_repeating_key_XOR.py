from utils import hamming, find_char_xor, repeated_encrypt
import base64

if __name__ == "__main__":
    test1 = "this is a test"
    test2 = "wokka wokka!!!"

    print(hamming(test1.encode(), test2.encode()))

    f = open("set1/6.txt", "r")
    bf = base64.b64decode(f.read())

    KEYSIZE = None
    keys = []
    H_DIST = float("inf")

    for i in range(2, 40):
        s1 = bf[0: i]
        s2 = bf[i : 2*i]
        s3 = bf[2*i : 3*i]
        s4 = bf[3*i : 4*i]

        d1 = hamming(s1, s2)/i
        d2 = hamming(s3, s4)/i
        d3 = hamming(s1, s3)/i
        d4 = hamming(s1, s4)/i
        d5 = hamming(s2, s3)/i
        d6 = hamming(s2, s4)/i
        h_dist = (d1+d2+d3+d4+d5+d6)/6

        keys.append((h_dist, i))

    skeys = dict(sorted(keys)[:3])

    #Keysize 29
    KEYSIZE = 29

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


    key = b"".join(keya)


    m = repeated_encrypt(bf, key)

    print(key)
    print(m)



