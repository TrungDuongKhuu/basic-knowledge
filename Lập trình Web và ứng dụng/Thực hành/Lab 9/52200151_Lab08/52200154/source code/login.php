<?php 
include 'db.php'

?>


<?php

    session_start();
    open_database();
    if (isset($_SESSION['user'])) {
        header('Location: index.php');
        exit();
    }

    $error = '';

    $user = '';
    $pass = '';

    if (isset($_POST['user']) && isset($_POST['pass'])) {
        $user = $_POST['user'];
        $pass = $_POST['pass'];

        if (empty($user)) {
            $error = 'Please enter your username';
        }
        else if (empty($pass)) {
            $error = 'Please enter your password';
        }
        else if (strlen($pass) < 6) {
            $error = 'Password must have at least 6 characters';
        } 
        // else if ($user == 'admin' && $pass == '123456') {
        //     // success

        //     $_SESSION['user'] = 'admin';
        //     $_SESSION['name'] = 'Mai Van Manh';

        //     header('Location: index.php');
        //     exit();
        else {
        // Gọi hàm login() để kiểm tra thông tin đăng nhập
            $login_result = login($user, $pass);

            // Xử lý kết quả trả về từ hàm login()
            if ($login_result['code'] == 0) {
                // Nếu không có lỗi, đăng nhập thành công
                $_SESSION['user'] = $user;
                // $_SESSION['name'] = $login_result['data']['name']; // Giả sử 'name' là một trường trong dữ liệu của người dùng

                header('Location: index.php');
                exit();
            } else {
                // Nếu có lỗi, gán thông báo lỗi cho biến $error
                $error = $login_result['error'];
            }
        }
    }



    function login($user, $pass)
    {
        //Check If user exist on DB
        $sql = "SELECT * FROM account WHERE username = ?";
        $conn = open_database();

        $stm = $conn->prepare($sql); // SQL Injection
        $stm->bind_param('s',$user);

        if(!$stm->execute()){
            return array('code'=>500,'error'=> 'Cannot execute command');
        }
        $result = $stm->get_result();

        if($result->num_rows == 0){
            return array('code'=>2,'error'=> 'User does not exist');
        }

        $data = $result->fetch_assoc();
        
        //Compare $pass with $pass on DB
        $hashed_password = $data['password'];
        if(!password_verify($pass,$hashed_password)){
            return array('code'=>2,'error'=> 'Invalid Password');
        }

        //Check if that user is activated (activated == 1)
        if($data['activated'] == 0){
            return array('code'=>2,'error'=> 'This account is not activated');
        }

        return array('code' => 0, 'error'=>'','data' => $data);
    }
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <title>User Login</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
    <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.5.1/jquery.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.16.0/umd/popper.min.js"></script>
    <script src="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.2/js/bootstrap.min.js"></script>
</head>
<body>
<div class="container">
    <div class="row justify-content-center">
        <div class="col-md-6 col-lg-5">
            <h3 class="text-center text-secondary mt-5 mb-3">User Login</h3>
            <form method="post" action="" class="border rounded w-100 mb-5 mx-auto px-3 pt-3 bg-light">
                <div class="form-group">
                    <label for="username">Username</label>
                    <input value="<?= $user ?>" name="user" id="user" type="text" class="form-control" placeholder="Username">
                </div>
                <div class="form-group">
                    <label for="password">Password</label>
                    <input name="pass" value="<?= $pass ?>" id="password" type="password" class="form-control" placeholder="Password">
                </div>
                <div class="form-group custom-control custom-checkbox">
                    <input <?= isset($_POST['remember']) ? 'checked' : '' ?> name="remember" type="checkbox" class="custom-control-input" id="remember">
                    <label class="custom-control-label" for="remember">Remember login</label>
                </div>
                <div class="form-group">
                    <?php
                        if (!empty($error)) {
                            echo "<div class='alert alert-danger'>$error</div>";
                        }
                    ?>
                    <button class="btn btn-success px-5">Login</button>
                </div>
                <div class="form-group">
                    <p>Don't have an account yet? <a href="register.php">Register now</a>.</p>
                    <p>Forgot your password? <a href="forgot.php">Reset your password</a>.</p>
                </div>
            </form>
            <p class="text-danger">Đăng nhập bằng tài khoản: <strong>admin</strong> - <strong>123456</strong></p>
            <p class="text-danger">Username và mật khẩu này đang viết trực tiếp trong code, cần bổ sung chức năng đọc database để lấy username và mật khẩu trong database</p>
        </div>
    </div>
</div>

</body>
</html>
