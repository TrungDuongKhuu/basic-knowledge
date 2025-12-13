document.addEventListener("DOMContentLoaded", function() {

    var form = document.querySelector('form');
    var email = document.getElementById('email');
    var password = document.getElementById('pwd');
    var errorMessage = document.querySelector('.errorMessage');


    function showError(message, field) {
        errorMessage.textContent = message;
        field.focus();
        field.addEventListener('input', function() {
            errorMessage.textContent = '';
        });
    }

    form.onsubmit = function(e) {

        e.preventDefault();

        if (email.value === '') {
            showError('Please enter your email', email);
            return false;
        }

        var emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/; 
        if (!emailRegex.test(email.value)) {
            showError('Your email is not correct', email);
            return false;
        }

        if (password.value === '') {
            showError('Please enter your password', password);
            return false;
        }

        if (password.value.length < 6) {
            showError('Your password must contain at least 6 characters', password);
            return false;
        }

        errorMessage.textContent = '';
        form.submit();
    };
});