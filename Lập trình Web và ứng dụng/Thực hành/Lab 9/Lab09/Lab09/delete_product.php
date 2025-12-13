<?php
header('Content-Type: application/json');

if ($_SERVER['REQUEST_METHOD'] !== 'DELETE') {
    http_response_code(405);
    echo json_encode(array("code" => 2, "message" => "DELETE method is not supported"));
    exit;
}

$id = isset($_GET['id']) ? $_GET['id'] : null;

if (empty($id) || !is_numeric($id)) {
    http_response_code(400);
    echo json_encode(array("code" => 1, "message" => "Invalid parameters"));
    exit;
}

// Your database connection and deletion logic here
// Delete product with $id from database

http_response_code(200);
echo json_encode(array("message" => "Product deleted successfully"));
?>
