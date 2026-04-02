import bcrypt
import time

def run_performance_test():
    passwords = [b"password123", b"admin", b"qwertyuiop"]
    rounds_to_test = [4, 8, 12, 14] # Testing various work factors
    
    print("--- Bcrypt Performance Testing ---")
    print("Testing how long it takes to hash passwords based on 'rounds' (work factor)")
    
    for r in rounds_to_test:
        print(f"\nTesting with {r} rounds:")
        start_time = time.time()
        
        for pwd in passwords:
            salt = bcrypt.gensalt(rounds=r)
            bcrypt.hashpw(pwd, salt)
            
        duration = time.time() - start_time
        avg_time = duration / len(passwords)
        
        print(f"Total time for {len(passwords)} hashes: {duration:.4f} seconds")
        print(f"Average time per hash: {avg_time:.4f} seconds")
        print(f"Hashes per second: {1/avg_time:.2f} H/s")

if __name__ == "__main__":
    run_performance_test()
