// Personcal Information
// Toggle Password
function togglePassword() {
    var passwordContainer = document.getElementById("passwork_container");
    var passwordField = passwordContainer.querySelector('input');
    var btneye = passwordContainer.querySelector('img');
    var initialSrc = "assets/eye-outline.svg";
    if (passwordField.type === "password") {
        passwordField.type = "text";
        btneye.src = initialSrc; 
    } else {
        passwordField.type = "password";
        btneye.src = "assets/eye-off-outline.svg";
    }
}

function togglePasswordModal(eyeIcon, inputId) {
    const passwordField = document.getElementById(inputId);
    const initialSrc = "assets/eye-off-outline.svg";
  
    if (passwordField.type === "password") {
      passwordField.type = "text";
      eyeIcon.src = "assets/eye-outline.svg"; 
    } else {
      passwordField.type = "password";
      eyeIcon.src = initialSrc;
    }
}  

// Change Password Modal
var change_infor_password = document.getElementById('change_infor_password');
var change_infor_password_modal = document.getElementById('change_infor_password_modal');
var cancel = document.getElementById('cancel');
change_infor_password.addEventListener('click', function(){
    change_infor_password_modal.style.display = 'block';
    document.body.style.overflow = "hidden";
})
cancel.addEventListener('click', function(){
    change_infor_password_modal.style.display = 'none';
    document.body.style.overflow = "auto";
})
window.addEventListener('click', function(event){
    if(event.target === change_infor_password_modal){
        change_infor_password_modal.style.display = 'none';
        document.body.style.overflow = "auto";
    }
})  
