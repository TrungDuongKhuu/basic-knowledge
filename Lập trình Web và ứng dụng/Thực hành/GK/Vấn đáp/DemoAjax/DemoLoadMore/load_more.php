<?php
include "../main/connectSQL.php";

$page = isset($_POST['page']) ? intval($_POST['page']) : 1;
$itemsPerPage = 8; // Số sản phẩm mỗi trang
$offset = ($page - 1) * $itemsPerPage;

$conn = connectDB();
$query = "SELECT idProduct, nameProduct, cost, price, category, img FROM PRODUCT LIMIT ?, ?";
$stmt = $conn->prepare($query);
$stmt->bind_param("ii", $offset, $itemsPerPage);
$stmt->execute();
$result = $stmt->get_result();

$products = array();
while ($row = $result->fetch_assoc()) {
    $products[] = $row;
}

echo json_encode($products);
?>
