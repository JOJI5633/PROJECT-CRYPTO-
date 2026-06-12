def KSA(key):
    S = list(range(256))
    j = 0
    key_bytes = [ord(c) for c in key]

    for i in range(256):
        j = (j + S[i] + key_bytes[i % len(key_bytes)]) % 256
        S[i], S[j] = S[j], S[i]

    return S


def PRGA(S, n):
    i = 0
    j = 0
    keystream = []

    for _ in range(n):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]

        t = (S[i] + S[j]) % 256
        keystream.append(S[t])

    return keystream


def rc4_encrypt(key, plaintext):
    S = KSA(key)
    keystream = PRGA(S, len(plaintext))

    ciphertext = []
    for i in range(len(plaintext)):
        c = ord(plaintext[i]) ^ keystream[i]
        ciphertext.append(c)

    return ciphertext


def rc4_decrypt(key, ciphertext):
    S = KSA(key)
    keystream = PRGA(S, len(ciphertext))

    plaintext = ""
    for i in range(len(ciphertext)):
        p = ciphertext[i] ^ keystream[i]
        plaintext += chr(p)

    return plaintext


if __name__ == "__main__":
    key = input("Enter key: ")
    plaintext = input("Enter plaintext: ")

    cipher = rc4_encrypt(key, plaintext)
    print("Ciphertext:", cipher)

    decrypted = rc4_decrypt(key, cipher)
    print("Decrypted:", decrypted)