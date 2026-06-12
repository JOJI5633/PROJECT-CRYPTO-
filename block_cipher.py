from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

def aes_encrypt(key, plaintext):
    key_bytes = key.encode('utf-8')
    key_bytes = key_bytes[:16].ljust(16, b'\0')  # AES-128 = 16 bytes

    cipher = AES.new(key_bytes, AES.MODE_ECB)
    padded_data = pad(plaintext.encode('utf-8'), AES.block_size)

    ciphertext = cipher.encrypt(padded_data)
    return ciphertext


def aes_decrypt(key, ciphertext):
    key_bytes = key.encode('utf-8')
    key_bytes = key_bytes[:16].ljust(16, b'\0')

    cipher = AES.new(key_bytes, AES.MODE_ECB)

    decrypted_data = cipher.decrypt(ciphertext)
    plaintext = unpad(decrypted_data, AES.block_size).decode('utf-8')

    return plaintext


if __name__ == "__main__":
    key = input("Enter 128-bit key (e.g., secretkey123456): ")
    plaintext = input("Enter plaintext: ")

    cipher_bytes = aes_encrypt(key, plaintext)
    print("Ciphertext (Hex):", cipher_bytes.hex())

    decrypted_text = aes_decrypt(key, cipher_bytes)
    print("Decrypted Plaintext:", decrypted_text)