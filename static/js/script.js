document.addEventListener('DOMContentLoaded', () => {
    const authForm = document.getElementById('auth-form');
    const toggleBtn = document.getElementById('toggle-form-btn');
    const primaryBtn = document.getElementById('primary-btn');
    const headerTitle = document.querySelector('.header h2');
    const headerSub = document.querySelector('.header p');
    const alertBox = document.getElementById('alert-box');
    
    let isLogin = true;

    // Toggle Registration / Login forms
    toggleBtn.addEventListener('click', () => {
        isLogin = !isLogin;
        
        if (isLogin) {
            headerTitle.textContent = "Welcome Back";
            headerSub.textContent = "Log in to access your secure dashboard.";
            primaryBtn.textContent = "Log In";
            toggleBtn.textContent = "Create an account";
        } else {
            headerTitle.textContent = "Create Account";
            headerSub.textContent = "Register a new secure account.";
            primaryBtn.textContent = "Register";
            toggleBtn.textContent = "Back to Login";
        }
        
        alertBox.classList.add('hidden');
        authForm.reset();
    });

    const showAlert = (message, isSuccess = false) => {
        alertBox.textContent = message;
        alertBox.className = `alert ${isSuccess ? 'success' : ''}`;
        alertBox.classList.remove('hidden');
    };

    authForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

        const endpoint = isLogin ? '/api/login' : '/api/register';
        
        try {
            const response = await fetch(endpoint, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            
            const data = await response.json();

            if (response.ok) {
                showAlert(data.message, true);
                if (isLogin) {
                    setTimeout(() => {
                        document.querySelector('.auth-container').classList.add('hidden');
                        document.getElementById('dashboard').classList.remove('hidden');
                        document.getElementById('dashboard-welcome').textContent = `Welcome, ${data.user}!`;
                    }, 1000);
                } else {
                    // On successful register, switch to login
                    setTimeout(() => {
                        toggleBtn.click();
                        showAlert("Registration successful, please log in.", true);
                    }, 1500);
                }
            } else {
                showAlert(data.error);
            }
        } catch (err) {
            showAlert("Network error occurred.");
        }
    });

    // Logout logic
    document.getElementById('logout-btn').addEventListener('click', () => {
        document.getElementById('dashboard').classList.add('hidden');
        document.querySelector('.auth-container').classList.remove('hidden');
        authForm.reset();
        alertBox.classList.add('hidden');
    });
});
