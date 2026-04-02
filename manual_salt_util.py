import hashlib
import secrets

def generate_salt(length: int = 16) -> str:
    """Generates a random cryptographic salt."""
    return secrets.token_hex(length)

def manual_hash_password(password: str, salt: str) -> str:
    """Hashes a password with a specific salt using SHA-256."""
    # Combine the password and the salt
    peppered = password + salt
    return hashlib.sha256(peppered.encode('utf-8')).hexdigest()

def manual_verify_password(plain_password: str, salt: str, hashed_password: str) -> bool:
    """Verifies a password given a separate salt and stored hash."""
    return manual_hash_password(plain_password, salt) == hashed_password
