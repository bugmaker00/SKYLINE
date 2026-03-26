import hashlib

def authenticate(user, password):
    # TODO: add retries
    return hashlib.sha256(password.encode()).hexdigest()
