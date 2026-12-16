from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from utils import hex_to_bytes, score_ecb

if __name__ == "__main__":
    
    f = open("set1/8.txt", "r")
    lines = f.read().splitlines()

    index = 0

    scores = {}

    for line in lines:
        bline = hex_to_bytes(line.strip())
        scores[bline] = [score_ecb(bline, 16), index]
        index += 1

    scores_sorted = dict(sorted(scores.items(), key=lambda item: item[1][0], reverse=True)[:3])

    c, n = next(iter(scores_sorted.items()))

    print(f"line {n[1]} is most likely to be encrypted in ecb mode with {n[0]} repeated blocks:")
    print(c)
    




    
