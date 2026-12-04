import hashlib
import os

def hash_file(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except (FileNotFoundError, PermissionError, OSError) as error:
        print(f"Error reading {file_path}: {error}")
        return None


print("FILEWATCH - HASHING ALL FILES")

folder = "test_folder"

for filename in os.listdir(folder):
    file_path = os.path.join(folder, filename)

    if os.path.isfile(file_path):
        file_hash = hash_file(file_path)

        if file_hash:
            print("\nFile:", filename)
            print("SHA-256:", file_hash)