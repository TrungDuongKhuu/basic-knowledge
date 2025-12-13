<?php
// These must be at the top of your script, not inside a function
use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\SMTP;
use PHPMailer\PHPMailer\Exception;

include 'db.php';

// Load Composer's autoloader
require 'vendor\autoload.php';
?>

<DOCTYPE html>
    <html lang="en">

    <head>
        <title>Reset user password</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
        <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.5.1/jquery.min.js"></script>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.16.0/umd/popper.min.js"></script>
        <script src="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.2/js/bootstrap.min.js"></script>
    </head>

    <body>
        <?php
        $error = '';
        $email = '';
        if (isset($_POST['email'])) {
            $email = $_POST['email'];

            if (empty($email)) {
                $error = 'Please enter your email';
            } else if (filter_var($email, FILTER_VALIDATE_EMAIL) == false) {
                $error = 'This is not a valid email address';
            } else {
                // reset password
                // echo 'good';
                // Initialize PHPMailer
                $mail = new PHPMailer(true);

                try {
                    // Server settings
                    // $mail->SMTPDebug = SMTP::DEBUG_SERVER;                      //Enable verbose debug output
                    $mail->isSMTP();                                            //Send using SMTP
                    $mail->Host       = 'smtp.gmail.com';                       //Set the SMTP server to send through
                    $mail->SMTPAuth   = true;                                   //Enable SMTP authentication
                    $mail->Username   = 'namhuynhfree@gmail.com';               //SMTP username
                    $mail->Password   = 'zbvn whtw giaa hwpn';                  //SMTP password
                    $mail->SMTPSecure = PHPMailer::ENCRYPTION_SMTPS;            //Enable implicit TLS encryption
                    $mail->Port       = 465;                                    //TCP port to connect to; use 587 if you have set `SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS`

                    //Recipients
                    $mail->setFrom('namhuynhfree@gmail.com', 'Hoài Nam');
                    $mail->addAddress($email);     //Add a recipient


                    // Content
                    $mail->isHTML(true);                                  //Set email format to HTML
                    $mail->Subject = 'Reset your password';
                    $mail->Body    = 'Click the following link to reset your password: <a href="http://localhost:8080/52200151_Lab08/source%20code/reset_password.php">Reset Password</a>';
                    $mail->AltBody = 'Please copy and paste the following URL into your browser\'s address bar to reset your password: http://localhost:8080/52200151_Lab08/source%20code/reset_password.php';
                    $mail->send();
                    
                } catch (Exception $e) {
                    $error = "Message could not be sent. Mailer Error: {$mail->ErrorInfo}";
                }
            }
        }
        ?>
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-md-6 col-lg-5">
                    <h3 class="text-center text-secondary mt-5 mb-3">Reset Password</h3>
                    <form method="post" action="" class="border rounded w-100 mb-5 mx-auto px-3 pt-3 bg-light">
                        <div class="form-group">
                            <label for="email">Email</label>
                            <input name="email" id="email" type="text" class="form-control" placeholder="Email address">
                        </div>
                        <div class="form-group">
                            <p>If your email exists in the database, you will receive an email containing the reset password instructions.</p>
                        </div>
                        <div class="form-group">
                            <?php
                            if (!empty($error)) {
                                echo "<div class='alert alert-danger'>$error</div>";
                            }
                            ?>
                            <button class="btn btn-success px-5">Reset password</button>
                        </div>
                    </form>

                </div>
            </div>
        </div>

    </body>

    </html>