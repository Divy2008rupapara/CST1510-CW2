"""
auth.py - Week 9: register and log in from the terminal.

Passwords are hashed with bcrypt. Users are kept in DATA/users.txt,
one per line: username,hash.
"""

from pathlib import Path

import bcrypt

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def generate_hash(password):
    """Turn a password into a bcrypt hash returned as text."""
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def is_valid_hash(password, hashed):
    """Return True if the password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def user_exists(username, path=USERS_FILE):
    """Return True if the username is already stored."""
    if not path.exists():
        return False

    with open(path, "r") as file:
        for line in file:
            if not line.strip():
                continue
            stored_name, _ = line.strip().split(",", 1)
            if stored_name.lower() == username.lower():
                return True
    return False


def register_user(username, password, path=USERS_FILE):
    """Add a new user. Return (success, message)."""
    username = username.strip()

    if not username or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if user_exists(username, path):
        return False, "That username is already taken."

    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as file:
        file.write(f"{username},{generate_hash(password)}\n")
    return True, "Registered. You can log in now."


def login_user(username, password, path=USERS_FILE):
    """Check a username and password. Return (success, message)."""
    if path.exists():
        with open(path, "r") as file:
            for line in file:
                if not line.strip():
                    continue
                stored_name, stored_hash = line.strip().split(",", 1)
                if stored_name.lower() == username.strip().lower():
                    if is_valid_hash(password, stored_hash):
                        return True, "Welcome back!"
                    break
    return False, "Wrong username or password."


def main():
    """Small terminal menu for registration and login."""
    while True:
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input(" > ").strip()

        if choice == "3":
            print("Goodbye!")
            break

        if choice in ("1", "2"):
            username = input("Username: ")
            password = input("Password: ")
            if choice == "1":
                ok, message = register_user(username, password)
            else:
                ok, message = login_user(username, password)
            print(("OK: " if ok else "NO: ") + message)


if __name__ == "__main__":
    main()
