from flask import Flask, request, jsonify, render_template
from hash_util import hash_password, verify_password
from manual_salt_util import generate_salt, manual_hash_password, manual_verify_password
import re
import time

app = Flask(__name__)

# Simulated Database - Insecure Plaintext Storage -> Upgraded
users = []

# Rate Limiting Tracker
# Format: { 'username': {'attempts': 0, 'locked_until': 0} }
login_attempts = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    # Phase 5: Enforce Password Policy (Minimum 8 chars, 1 number, 1 uppercase)
    if not re.match(r'^(?=.*[A-Z])(?=.*\d).{8,}$', password):
        return jsonify({'error': 'Password must be at least 8 characters long, contain 1 number and 1 uppercase letter.'}), 400

    # Vulnerability: No check if user already exists (will add later)
    for u in users:
        if u['username'] == username:
            return jsonify({'error': 'Username already exists'}), 400

    # Phase 3: Manual Salt Management
    # Instead of bcrypt doing it behind the scenes, we do it explicitly:
    salt = generate_salt()
    hashed_pwd = manual_hash_password(password, salt)
    
    new_user = {
        'username': username,
        'password': hashed_pwd,
        'salt': salt
    }
    users.append(new_user)

    return jsonify({'message': 'User registered successfully!'}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password are required'}), 400

    # Phase 5: Rate Limiting
    current_time = time.time()
    if username in login_attempts:
        if login_attempts[username]['locked_until'] > current_time:
            return jsonify({'error': 'Account locked. Try again later.'}), 429
        elif login_attempts[username]['locked_until'] != 0:
            # Lockout expired, reset
            login_attempts[username] = {'attempts': 0, 'locked_until': 0}

    # Initialize tracking if not present
    if username not in login_attempts:
        login_attempts[username] = {'attempts': 0, 'locked_until': 0}

    for u in users:
        if u['username'] == username:
            # Phase 3: Manual Verification leveraging the stored separate salt
            if manual_verify_password(password, u['salt'], u['password']):
                # Reset attempts on success
                login_attempts[username] = {'attempts': 0, 'locked_until': 0}
                return jsonify({'message': 'Login successful!', 'user': username}), 200
            else:
                break # Move to generic error
    
    # Failed Login Protocol
    login_attempts[username]['attempts'] += 1
    if login_attempts[username]['attempts'] >= 5:
        # Lock out for 5 minutes (300 seconds)
        login_attempts[username]['locked_until'] = current_time + 300
        return jsonify({'error': 'Account locked due to too many failed attempts.'}), 429

    # Phase 5: Secure Error Messages (No Username Enumeration)
    return jsonify({'error': 'Invalid credentials!'}), 401

if __name__ == '__main__':
    app.run(debug=True, port=5000)
