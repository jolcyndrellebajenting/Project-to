const signupBtn = document.getElementById('sign-up-btn');
const loginBtn = document.getElementById('sign-in-btn');
const startBtn = document.getElementById('start-btn');
const restartBtn = document.getElementById('restart-btn');
    
signupBtn.addEventListener('click', () => {
    window.location.href = '/signup';
});

loginBtn.addEventListener('click', () => {
    window.location.href = '/login';
});
startBtn.addEventListener('click', () => {
    window.location.href = '/dashboard';
});
restartBtn.addEventListener('click', () => {
    window.location.href = '/playtime';
});