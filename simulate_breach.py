import hashlib
from manual_salt_util import manual_hash_password

# Simulated Database Dump
stolen_db = [
    {"username": "admin", "password_hash": "e1f13b6b69b5...fake", "salt": "1234567890abcdef"},
    {"username": "user1", "password_hash": "2f41bb2df6bb4f3b7bfed7d2d3aef653da9f13e55c3c0b02eb5bb45ee5d97f48", "salt": "a1b2c3d4e5f6g7h8"}, # password is '123456'
    {"username": "user2", "password_hash": "fc2f768dbcb1100f9ebfcad18ff35dfca0b76e33db3113de55cebc74cbbb8cbf", "salt": "h8g7f6e5d4c3b2a1"}  # password is 'password'
]

wordlist = ["123456", "password", "admin123", "qwerty"]

def attempt_crack():
    print("--- Initiating Offline Dictionary Attack (Manual Salting Simulation) ---")
    print(f"Wordlist size: {len(wordlist)} words\n")
    
    for record in stolen_db:
        username = record['username']
        target_hash = record['password_hash']
        salt = record['salt']
        
        print(f"[*] Attacking user '{username}'...")
        compromised = False
        
        for word in wordlist:
            # We must pepper/salt it the same way the server did
            attempt_hash = manual_hash_password(word, salt)
            if attempt_hash == target_hash:
                print(f"[+] SUCCESS! Password cracked for '{username}': {word}")
                compromised = True
                break
                
        if not compromised:
            print(f"[-] FAILED! Password not in wordlist for '{username}'")
        print("-" * 40)

if __name__ == "__main__":
    attempt_crack()
