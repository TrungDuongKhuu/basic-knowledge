<?php
header('Content-Type: application/json');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(array("code" => 2, "message" => "POST method is not supported"));
    exit;
}

$inputJSON = file_get_contents('php://input');
$input = json_decode($inputJSON, true);

if (empty($input) || !isset($input['name']) || !isset($input['price']) || !isset($input['desc'])) {
    http_response_code(400);
    echo json_encode(array("code" => 1, "message" => "Invalid parameters"));
    exit;
}

// Your database connection and insertion logic here
// Use $input['name'], $input['price'], $input['desc'] to insert into database

http_response_code(201);
echo json_encode(array("message" => "Product added successfully"));
?>
