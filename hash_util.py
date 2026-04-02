import bcrypt

def hash_password(password: str) -> str:
    """
    Hashes a plaintext password using bcrypt with a default workload.
    """
    # bcrypt requires bytes, so we encode the string
    password_bytes = password.encode('utf-8')
    
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    
    # Return the string representation of the hash so it can be stored easily
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plaintext password against a hashed password.
    """
    password_bytes = plain_password.encode('utf-8')
    hash_bytes = hashed_password.encode('utf-8')
    
    # checkpw securely compares the hash
    return bcrypt.checkpw(password_bytes, hash_bytes)
