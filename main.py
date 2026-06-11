from hashing import store_password
from strength_checker import check_strength
import json

users = {}

while True:
    print("\n1. Register User")
    print("2. View Stored Hashes")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        username = input("Enter username: ")
        password = input("Enter password: ")

        strength = check_strength(password)
        print("Password Strength:", strength)

        data = store_password(password)
        users[username] = data

        print("User stored securely (hashed + salted)")

    elif choice == "2":
        print(json.dumps(users, indent=4))

    elif choice == "3":
        break