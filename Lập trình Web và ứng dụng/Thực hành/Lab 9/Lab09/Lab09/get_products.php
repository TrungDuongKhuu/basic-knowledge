<?php
header('Content-Type: application/json');

if ($_SERVER['REQUEST_METHOD'] !== 'GET') {
    http_response_code(405);
    echo json_encode(array("code" => 2, "message" => "GET method is not supported"));
    exit;
}

// Your database connection and retrieval logic here to fetch all products

// Example response
$products = []; // Fetch products from database
echo json_encode($products);
?>
