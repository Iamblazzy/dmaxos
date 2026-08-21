import os
import json
import base64
import hashlib
import subprocess
import getpass

VAULT_DIR = os.path.expanduser("~/dmaxos/vault")
DATA_FILE = os.path.join(VAULT_DIR, "vault.enc")

os.makedirs(VAULT_DIR, exist_ok=True)


def derive_key(password):
    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


def encrypt_data(data, password):
    raw = json.dumps(
        data,
        ensure_ascii=False
    ).encode("utf-8")

    key = derive_key(password).encode()

    process = subprocess.run(
        [
            "openssl",
            "enc",
            "-aes-256-cbc",
            "-pbkdf2",
            "-salt",
            "-pass",
            "stdin"
        ],
        input=key,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if process.returncode != 0:
        raise RuntimeError(
            process.stderr.decode(
                errors="replace"
            )
        )

    # Encrypt actual JSON using openssl again with password.
    process = subprocess.run(
        [
            "openssl",
            "enc",
            "-aes-256-cbc",
            "-pbkdf2",
            "-salt",
            "-pass",
            "stdin"
        ],
        input=password.encode() + b"\n" + raw,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if process.returncode != 0:
        raise RuntimeError(
            process.stderr.decode(
                errors="replace"
            )
        )

    return base64.b64encode(
        process.stdout
    ).decode()


def decrypt_data(encoded, password):

    encrypted = base64.b64decode(encoded)

    process = subprocess.run(
        [
            "openssl",
            "enc",
            "-d",
            "-aes-256-cbc",
            "-pbkdf2",
            "-salt",
            "-pass",
            "stdin"
        ],
        input=password.encode() + b"\n" + encrypted,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if process.returncode != 0:
        raise ValueError("Wrong password or corrupted vault")

    return json.loads(
        process.stdout.decode("utf-8")
    )


def save_vault(data, password):

    encrypted = encrypt_data(
        data,
        password
    )

    with open(
        DATA_FILE,
        "w",
        encoding="utf-8"
    ) as f:
        f.write(encrypted)


def load_vault(password):

    if not os.path.exists(DATA_FILE):
        return {}

    with open(
        DATA_FILE,
        "r",
        encoding="utf-8"
    ) as f:
        encoded = f.read()

    return decrypt_data(
        encoded,
        password
    )


def create_vault():

    print()
    print("=== D-MAX SECURE VAULT ===")

    password = getpass.getpass(
        "Create master password: "
    )

    if not password:
        print("Password cannot be empty.")
        return None

    confirm = getpass.getpass(
        "Confirm password: "
    )

    if password != confirm:
        print("Passwords do not match.")
        return None

    save_vault({}, password)

    print()
    print("✓ Secure vault created.")

    return password


def login():

    if not os.path.exists(DATA_FILE):
        return create_vault()

    print()
    print("=== D-MAX SECURE VAULT ===")

    password = getpass.getpass(
        "Master password: "
    )

    try:
        load_vault(password)
        print("✓ Vault unlocked.")
        return password

    except Exception:
        print("✗ Wrong password or damaged vault.")
        return None


def vault_menu(password):

    try:
        data = load_vault(password)

    except Exception:
        print("Unable to unlock vault.")
        return

    while True:

        print("""
╔══════════════════════════════════╗
║        D-MAX SECURE VAULT        ║
╠══════════════════════════════════╣
║  1. New Note                     ║
║  2. View Note                    ║
║  3. List Notes                   ║
║  4. Delete Note                  ║
║  5. Exit                         ║
╚══════════════════════════════════╝
""")

        choice = input("VAULT > ").strip()

        if choice == "1":

            title = input(
                "Note title: "
            ).strip()

            if not title:
                print("Title cannot be empty.")
                continue

            content = input(
                "Note content: "
            )

            data[title] = content

            save_vault(
                data,
                password
            )

            print("✓ Encrypted note saved.")

        elif choice == "2":

            title = input(
                "Note title: "
            ).strip()

            if title not in data:
                print("Note not found.")
                continue

            print()
            print("----- NOTE -----")
            print(data[title])
            print("----------------")

        elif choice == "3":

            if not data:
                print("Vault is empty.")
                continue

            print()
            print("Encrypted notes:")

            for number, title in enumerate(
                data.keys(),
                1
            ):
                print(
                    f"{number}. {title}"
                )

        elif choice == "4":

            title = input(
                "Note title: "
            ).strip()

            if title not in data:
                print("Note not found.")
                continue

            confirm = input(
                f"Delete '{title}'? (yes/no): "
            ).strip().lower()

            if confirm == "yes":

                del data[title]

                save_vault(
                    data,
                    password
                )

                print("✓ Note deleted.")

        elif choice == "5":

            print("Vault locked.")
            break

        else:

            print("Invalid option.")


def main():

    if not os.path.exists(DATA_FILE):

        password = create_vault()

    else:

        password = login()

    if password:
        vault_menu(password)


if __name__ == "__main__":
    main()
