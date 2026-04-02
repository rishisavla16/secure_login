# Secure Login Application

This repository tracks the lifecycle of building a secure authentication system from scratch using Python (Flask) and HTML/CSS/JS. The project deliberately started with severe security vulnerabilities (plaintext password storage) and was incrementally upgraded across six specific phases to implement modern defense mechanisms.

## Implementation Phases

### Phase 1: Environment Setup & Vulnerable Baseline
We established a minimal web application featuring login and registration pages using standard HTML, CSS, and vanilla JS. The backend was deliberately implemented with catastrophic flaws: passwords were saved in an array exactly as they were typed, and endpoints leaked information on whether usernames existed (Username Enumeration). 

### Phase 2: Basic Hashing
To prevent a database dump from immediately leaking active user credentials, we introduced cryptographic hashing utilizing `bcrypt`. Using `hash_util.py`, passwords were computationally scrambled into irreversible data strings before storage. 

### Phase 3: Manual and Automatic Salting
To thwart "Rainbow Table" and precomputation attacks, we integrated **Salts**—cryptographically random strings mathematically appended to every password prior to hashing. We explicitly simulated manual salting (using `manual_salt_util.py`) to observe how identical passwords produce totally separated, unique hashes, before reverting endpoints to implicitly utilize `bcrypt`'s native combined hash outputs.

### Phase 4: Attack Simulations & Testing
Through `simulate_breach.py` and `benchmark.py`, we stress-tested the framework:
- By configuring the hashing algorithms to operate around ~10-12 iterative rounds (creating an artificial latency of roughly 250ms), we massively derailed dictionary attacks.
- We proved via code that offline cracking scripts take significantly longer to iterate through even simple passwords when forced to generate new permutations matching unique user salts.

### Phase 5: Modern Enhancements
We bolstered application logic by integrating critical Best Practices:
- **Rate-Limiting & Lockouts:** Added a mechanism to count rapid invalid authentication attempts per user, eventually freezing the account login action for 5 minutes if brute-force is detected.
- **Regex Password Policies:** Enforced strict password strength validations (requiring uppercase letters and digits, and at least 8 characters) during registration.
- **Obfuscated Responses:** Unified all error response statuses at the `/api/login` route behind the message `"Invalid credentials"`, preventing attackers from enumerating valid account names.

### Phase 6: Documentation and Finalization
Finally, we structured all of the vulnerability lessons learned into comprehensive artifacts detailing password migration workflows, secure password guidelines, and clean logging configurations.