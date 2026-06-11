# Password Hashing and Security Analysis System

## Objective
The objective of this project is to demonstrate secure password storage using hashing and salting techniques and to analyze password strength
using Python.

## Features
* User registration
* Password strength checking
* Random salt generation
* SHA-256 password hashing
* Secure storage simulation
* Command-line interface

## Tools Used
* Python 3
* hashlib
* os
* json (optional for storage)

## How to Run
1. Open the project folder in VS Code or Command Prompt.
2. Run: py main.py
3. Select an option from the menu:
* 1: Register User
* 2: View Stored Hashes
* 3: Exit

## Sample Output
1. Register User
2. View Stored Hashes
3. Exit

Enter choice: 1

Enter username: aswini

Enter password: aswini.123456789

Password Strength: Medium

User stored securely (hashed + salted)

## Conclusion
This project demonstrates how passwords can be stored securely by hashing them with a unique salt instead of saving them in plain text. 
It also evaluates password strength and highlights the importance of strong passwords in cybersecurity.
