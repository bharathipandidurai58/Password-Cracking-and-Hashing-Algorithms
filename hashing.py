import hashlib
import os

def generate_salt():
    return os.urandom(16).hex()

def hash_password(password, salt):
    return hashlib.sha256((password + salt).encode()).hexdigest()

def store_password(password):
    salt = generate_salt()
    hashed = hash_password(password, salt)
    return {"salt": salt, "hash": hashed}