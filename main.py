# CLI Password Manager
# Apr 29, 2026
# Joshua Lopez
# Test committ

"""
Store passwords in an encrypted local file
Commands: add, get, list, delete
Use something like cryptography (or simple hashing if you want lightweight)
Good practice: file I/O + basic security thinking
"""

import sys
import os
from cryptography.fernet import Fernet

def get_fernet(path: str = "key.key") -> Fernet:
    if not os.path.exists(path):
        key = Fernet.generate_key()
        with open(path, "wb") as f:
            f.write(key)
    else:
        with open(path, "rb") as f:
            key = f.read()

    return Fernet(key)

# Test command to decrypt the full list
def read_all(fernet: Fernet, path: str = "passwords.txt"):
    with open(path, "rb") as file:
        for line in file:
            decrypted = fernet.decrypt(line.strip())
            print(decrypted.decode())

# Add a password to the list
def add(fernet: Fernet, loc: str, password: str, path: str = "passwords.txt"):
    encrypted = fernet.encrypt(loc.encode() + ": ".encode() + password.encode())

    with open(path, "ab") as file:
        file.write(encrypted + b"\n")


def get(fernet: Fernet, target_password: str, path: str = "passwords.txt"):
    with open(path, "rb") as file:
        for line in file:
            if fernet.decrypt(line.strip()).decode().split(":")[0] == target_password:
                decrypted = fernet.decrypt(line.strip()).decode().split(":")[1]
                print(decrypted)

def list(fernet: Fernet, path: str = "passwords.txt"):
    with open(path, "rb") as file:
        for line in file:
            decrypted = fernet.decrypt(line.strip()).decode().split(":")[0]
            print(decrypted)

def delete(fernet: Fernet, target_password: str, path: str = "passwords.txt"):
        remaining = []

        # Read and filter
        with open(path, "rb") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    decrypted = fernet.decrypt(line).decode().split(":")[0]

                    if decrypted != target_password:
                        remaining.append(line)
                except Exception:
                    # Skip corrupted lines instead of crashing
                    continue

        # Rewrite file with remaining entries
        with open(path, "wb") as file:
            for entry in remaining:
                file.write(entry + b"\n")
                




def main():
    """Main execution logic"""

    fernet = get_fernet()

    if sys.argv[1] == "add":
        
        add(fernet, sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "get":
        get(fernet, sys.argv[2])
    elif sys.argv[1] == "list":
        list(fernet)
    elif sys.argv[1] == "delete":
        delete(fernet, sys.argv[2])
    elif sys.argv[1] == "read_all":
        read_all(fernet)
    else:
        print("Invalid command")


if __name__ == "__main__":
    main()


