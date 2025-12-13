<?php
header('Content-Type: application/json');

if ($_SERVER['REQUEST_METHOD'] !== 'GET') {
    http_response_code(405);
    echo json_encode(array("code" => 2, "message" => "GET method is not supported"));
    exit;
}

$id = isset($_GET['id']) ? $_GET['id'] : null;

if (empty($id) || !is_numeric($id)) {
    http_response_code(400);
    echo json_encode(array("code" => 1, "message" => "Invalid parameters"));
    exit;
}

// Your database connection and retrieval logic here to fetch product by id

// Example response
$product = []; // Fetch product from database
echo json_encode($product);
?>
