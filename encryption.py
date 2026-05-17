from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

key = b'1234567890123456'

def encrypt_file(file_path):

    cipher = AES.new(key, AES.MODE_EAX)

    with open(file_path, 'rb') as file:
        data = file.read()

    ciphertext, tag = cipher.encrypt_and_digest(data)

    with open(file_path, 'wb') as file:
        file.write(cipher.nonce)
        file.write(tag)
        file.write(ciphertext)

    print("File Encrypted")