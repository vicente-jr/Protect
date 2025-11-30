
from cryptography.fernet import Fernet
import os

def load_key():
    return open("key.key", "rb").read()

def decrypt_files():
    path = "arquivos_teste"
    key = load_key()
    f = Fernet(key)

    for file in os.listdir(path):
        file_path = os.path.join(path, file)
        with open(file_path, "rb") as encrypted_file:
            data = encrypted_file.read()

        decrypted = f.decrypt(data)

        with open(file_path, "wb") as decrypted_file:
            decrypted_file.write(decrypted)

    print("Arquivos restaurados!")

if __name__ == "__main__":
    decrypt_files()
