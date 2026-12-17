
from encryption import encrypt_file, decrypt_file

original = b"Hello! This is my secret file."

password = "my-secret-password"

encrypted = encrypt_file(original, password)
decrypted = decrypt_file(encrypted, password)

print("Original:", original)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

assert original == decrypted
print("SUCCESS: Encryption and decryption work!")
