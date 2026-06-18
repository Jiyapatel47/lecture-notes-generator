import os

LAST_FILE = "uploads/latest.txt"

def get_latest_file():

    if not os.path.exists(LAST_FILE):

        with open(LAST_FILE, "w") as f:
            f.write("")

        print("latest.txt recreated")

        return None

    with open(LAST_FILE, "r") as f:
        file_path = f.read().strip()

    if not file_path:

        return None

    if not os.path.exists(file_path):

        return None

    print("\nSELECTED FILE:")
    print(file_path)

    return file_path