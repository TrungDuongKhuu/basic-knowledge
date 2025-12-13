<?php
session_start();
if (!isset($_SESSION['user'])) {
    header('Location: login.php');
    exit();
}

include 'db.php';

if (!isset($_GET['id'])) {
    echo "ID sản phẩm không được cung cấp";
    exit();
}

$id = $_GET['id'];

$conn = open_database();

$sql = "DELETE FROM product WHERE id = $id";

if ($conn->query($sql) === TRUE) {
    header('Location: index.php');
    exit();
} else {
    echo "Lỗi xóa sản phẩm: " . $conn->error;
}

$conn->close();
?>
