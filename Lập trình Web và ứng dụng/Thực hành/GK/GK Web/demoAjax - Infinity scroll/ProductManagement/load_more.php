<?php
include "../main/connectSQL.php";

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $page = intval($_POST['page']);
    $limit = 4; // Số sản phẩm mỗi trang
    $offset = ($page - 1) * $limit;

    try {
        $conn = connectDB();
        $query = "SELECT idProduct, nameProduct, cost, price, category, img FROM PRODUCT LIMIT ?, ?";
        $stmt = $conn->prepare($query);
        $stmt->bind_param('ii', $offset, $limit);
        $stmt->execute();
        $result = $stmt->get_result();

        if ($result->num_rows == 0) {
            echo json_encode([]); // Trả về mảng rỗng nếu không còn sản phẩm
            exit();
        }

        $results = array();
        while ($row = $result->fetch_assoc()) {
            $results[] = $row;
        }
        echo json_encode($results);
        exit();

    } catch (Exception $e) {
        echo json_encode(["Lỗi kết nối, không thể tải sản phẩm"]);
        exit();
    }
}
?>
