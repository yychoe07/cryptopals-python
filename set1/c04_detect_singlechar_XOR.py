from utils import single_char_decrypt_str, score_eng


if __name__ == "__main__":
    f = open("set1/file4.txt", "r")
    lines = f.read().splitlines()

    best_score = float("-inf")
    best_key = None
    best_plaintext = b""

    for line in lines:
        for i in range(256):
            key = format(i, "02x")
            score = 0.0
            m = single_char_decrypt_str(line, key)
            if m == None:
                continue
            score = score_eng(m)
            if score > best_score:
                best_score = score
                best_key = key
                best_plaintext = m

    print(best_score)
    print(best_key)
    print(best_plaintext)