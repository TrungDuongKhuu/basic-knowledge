const container = document.querySelector('.container');
const loginLink = document.querySelector('.login_link');
const RegisterLink = document.querySelector('.register_link');
const RegisterBtn = document.getElementById('btn_register');
const DoneBtn = document.getElementById('btn_done');


RegisterLink.addEventListener('click', () => {
    container.classList.add('active');
    document.title = "Đăng ký";
})

loginLink.addEventListener('click', () => {
    container.classList.remove('active');
    document.title = "Đăng nhập";
});

RegisterBtn.addEventListener('click', () => {
    container.classList.remove('active');
    container.classList.add('active2');
    document.title = "Thông báo";
});

DoneBtn.addEventListener('click', () => {
    container.classList.remove('active2');
    document.title = "Đăng nhập";
});

