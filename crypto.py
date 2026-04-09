from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Hash import SHA256

# tạo key từ số (tạm thời)
def get_key(password):
    return SHA256.new(password.encode()).digest()[:16]

def encrypt(message, key):
    cipher = AES.new(key, AES.MODE_CFB)
    ciphertext = cipher.encrypt(message.encode())
    return cipher.iv + ciphertext

def decrypt(ciphertext, key):
    iv = ciphertext[:16]
    data = ciphertext[16:]
    cipher = AES.new(key, AES.MODE_CFB, iv=iv)
    return cipher.decrypt(data).decode()

from Crypto.Random import random

# Diffie-Hellman
def generate_dh():
    p = 23
    g = 5

    private = random.randint(1, p-1)
    public = pow(g, private, p)

    return p, g, private, public

def compute_shared(public_other, private, p):
    return pow(public_other, private, p)
# test
if __name__ == "__main__":
    # Diffie-Hellman
    p, g, a_private, A_public = generate_dh()
    _, _, b_private, B_public = generate_dh()

    shared_key = compute_shared(B_public, a_private, p)

    print("Shared key:", shared_key)

    # chuyển sang key AES
    key = get_key(str(shared_key))

    # test encrypt/decrypt
    msg = "gay bro"
    enc = encrypt(msg, key)
    print("Encrypted:", enc)

    dec = decrypt(enc, key)
    print("Decrypted:", dec)
    