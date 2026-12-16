#Reusuable cryptographic helpers for Cryptopals

#Mapping for base64 encoding
B64_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
#convert hex to bytes
def hex_to_bytes(hex_str: str) -> bytes:
    '''
    array = []
    for i in range(0, len(hex_str), 2):
        val = int(hex_str[i: i+2], 16)
        array.append(val)
    return bytes(array)
    '''
    return bytes (int(hex_str[i : i+2], 16) for i in range(0, len(hex_str), 2))


#convert bytes to b64
def bytes_to_b64(bytes_data: bytes) -> str:
    out = []
    for i in range(0, len(bytes_data), 3):
        pad1 = False
        pad2 = False
        b0 = bytes_data[i]
        if (i + 1 >= len(bytes_data)):
            b1 = 0
            pad1 = True
        else:
            b1 = bytes_data[i+1]
        if (i+2 >= len(bytes_data)):
            b2 = 0
            pad2 = True
        else:
            b2 = bytes_data[i+2]
        x = (b0 << 16) | (b1 << 8) | b2  
        idx0 = (x >> 18) & 0x3F
        idx1 = (x >> 12) & 0x3F

        x2 = '='
        x3 = '='

        if not pad1:
            idx2 =(x >> 6) & 0x3F
            x2 = B64_ALPHABET[idx2]
        if not pad2:
            idx3 = x & 0x3F
            x3 = B64_ALPHABET[idx3]

        val = B64_ALPHABET[idx0] + B64_ALPHABET[idx1] + x2 + x3
        out.append(val)
    return "".join(out)


# XOR two bytes of equal length
def fixed_xor(bytes1: bytes, bytes2: bytes) -> bytes:
    if len(bytes1) != len(bytes2):
        return

    return bytes(a^b for a, b in zip(bytes1, bytes2))

#single character xor decrypt

def single_char_decrypt_str(c: str, k0: str) -> bytes:
    ka = []
    for i in range(0, len(c), 2):
        ka.append(k0)
    k = "".join(ka)

    cb = hex_to_bytes(c)
    kb = hex_to_bytes(k)
    m = fixed_xor(cb, kb)
    return m

def single_char_decrypt(c: bytes, k0 : bytes) -> bytes:
    ka = []
    for i in range(0, len(c)):
        ka.append(k0)
    k = b"".join(ka)
    
    m = fixed_xor(c, k)
    return m


#score english
#englishh freq table

ENG_FREQ = {
    ' ': 13.0, 'e': 12.7, 't': 9.1, 'a': 8.2, 'o': 7.5, 'i': 7.0,
    'n': 6.7,  's': 6.3,  'h': 6.1, 'r': 6.0, 'd': 4.3, 'l': 4.0,
    'c': 2.8,  'u': 2.8,  'm': 2.4, 'w': 2.4, 'f': 2.2, 'g': 2.0,
    'y': 2.0,  'p': 1.9,  'b': 1.5, 'v': 1.0, 'k': 0.8, 'j': 0.15,
    'x': 0.15, 'q': 0.10, 'z': 0.07,
}

def score_eng(line: bytes) -> float:
    score = 0.0
    for byte in line:
        if (byte < 32 and byte!= 10) or byte > 126:
            score -= 20.0
        else:
            b = chr(byte).lower()
            score = score + ENG_FREQ.get(b, 0)
    return score

#repeated key xor encoding
def repeated_encrypt(m: bytes, k: bytes) -> bytes:
    c = []
    i = 0
    l = len(k)
    for a in range(len(m)):
        c.append(fixed_xor(m[a:a+1], k[i%l:i%l+1]))
        i += 1
    cipher = b"".join(c)
    return cipher

#hamming distance/edit distance function
def hamming(b1: str, b2: str) -> int:
    dist = 0

    for a, b in zip(b1, b2):
        dist += (a^b).bit_count()

    return dist


#best single char xor
def find_char_xor(block: bytes) -> bytes:
    best_score = float("-inf")
    best_key = None

    for i in range(256):
        key = format(i, "02x")
        keyb = hex_to_bytes(key)
        score = 0.0
        m = single_char_decrypt(block, keyb)
        if m == None:
            continue
        score = score_eng(m)
        if score > best_score:
            best_score = score
            best_key = keyb

    return best_key

#score repeated blocks 
def score_ecb(line: bytes, bsize: int) -> int:
    blocks = [line[i:i+bsize] for i in range(0, len(line), bsize)]
    return (len(blocks) - len(set(blocks)))