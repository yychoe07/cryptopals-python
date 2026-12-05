from utils import hamming

if __name__ == "__main__":
    test1 = "this is a test"
    test2 = "wokka wokka!!!"

    print(hamming(test1.encode(), test2.encode()))

    f = open("set1/6.txt", "r")

    KEYSIZE = None