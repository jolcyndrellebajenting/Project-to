const signInLink = document.getElementById('signInLink');

signInLink.addEventListener('click', () => {
    window.location.href = '/login';
});

const signupBtn = document.getElementById('signup-submit-btn');

signupBtn.addEventListener('click', (e) => {
    e.preventDefault();
    window.location.href = '/home';
});