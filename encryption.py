import os
import base64
import hashlib 
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_file(data,password):
    salt = os.urandom(16)

    key = hashlib.pbkdf2_hmac("sha256",password.encode(),salt,600000,dklen=32)
    aes = AESGCM(key)
    nonce = os.urandom(12)
    encrypted_data = aes.encrypt(nonce,data,None)
    return salt + nonce + encrypted_data

def decrypt_file(encrypted_data,password):
    try:
        salt = encrypted_data[:16]
        nonce = encrypted_data[16:28]
        ciphertext = encrypted_data[28:]

        key = hashlib.pbkdf2_hmac("sha256",password.encode(),salt,600000,dklen=32)
        aes = AESGCM(key)
        decrypted_data = aes.decrypt(nonce,ciphertext,None)
        return decrypted_data
    except Exception as e:
        print(f"Decryption failed: {e}")
        return None 