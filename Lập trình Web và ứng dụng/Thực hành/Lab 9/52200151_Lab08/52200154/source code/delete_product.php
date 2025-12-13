<?php
session_start();
if (!isset($_SESSION['user'])) {
    header('Location: login.php');
    exit();
}

// Include database connection file
include 'db.php';

// Check if ID parameter is provided
if (!isset($_GET['id'])) {
    echo "ID sản phẩm không được cung cấp";
    exit();
}

// Get the ID parameter from the URL
$id = $_GET['id'];

// Connect to the database
$conn = open_database();

// Prepare the delete statement
$sql = "DELETE FROM product WHERE id = $id";

// Execute the delete statement
if ($conn->query($sql) === TRUE) {
    // If delete operation is successful, redirect back to index.php
    header('Location: index.php');
    exit();
} else {
    echo "Lỗi xóa sản phẩm: " . $conn->error;
}

// Close the database connection
$conn->close();
?>
