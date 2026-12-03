from utils import repeated_encrypt
if __name__ == "__main__":
    m = "Burning 'em, if you ain't quick and nimble\nI go crazy when I hear a cymbal"
    k = "ICE"
    print(m)
    print(repeated_encrypt(m, k).hex())