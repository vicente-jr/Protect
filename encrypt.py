
from cryptography.fernet import Fernet
import os

def generate_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    return open("key.key", "rb").read()

def encrypt_files():
    path = "arquivos_teste"
    key = load_key()
    f = Fernet(key)

    for file in os.listdir(path):
        file_path = os.path.join(path, file)
        with open(file_path, "rb") as original_file:
            data = original_file.read()

        encrypted = f.encrypt(data)

        with open(file_path, "wb") as encrypted_file:
            encrypted_file.write(encrypted)

    print("Criptografia concluída!")

if __name__ == "__main__":
    generate_key()
    encrypt_files()
