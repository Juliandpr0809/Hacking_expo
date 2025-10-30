document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const formData = new FormData(this);
    
    try {
        const response = await fetch('/login', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            setTimeout(() => {
                window.location.href = data.redirect;
            }, 500);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error al procesar la solicitud');
    }
});

document.querySelector('.create-account-btn').addEventListener('click', function(e) {
    e.preventDefault();
    alert('Esta es una demostración educativa');
});

document.querySelector('.forgot-password').addEventListener('click', function(e) {
    e.preventDefault();
    alert('Esta es una demostración educativa');
});
