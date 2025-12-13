<?php
header('Content-Type: application/json');

if ($_SERVER['REQUEST_METHOD'] !== 'PUT') {
    http_response_code(405);
    echo json_encode(array("code" => 2, "message" => "PUT method is not supported"));
    exit;
}

$inputJSON = file_get_contents('php://input');
$input = json_decode($inputJSON, true);

$id = isset($_GET['id']) ? $_GET['id'] : null;

if (empty($id) || !is_numeric($id) || empty($input)) {
    http_response_code(400);
    echo json_encode(array("code" => 1, "message" => "Invalid parameters"));
    exit;
}

// Your database connection and update logic here
// Use $input['name'], $input['price'], $input['desc'] to update the product with $id

http_response_code(200);
echo json_encode(array("message" => "Product updated successfully"));
?>
