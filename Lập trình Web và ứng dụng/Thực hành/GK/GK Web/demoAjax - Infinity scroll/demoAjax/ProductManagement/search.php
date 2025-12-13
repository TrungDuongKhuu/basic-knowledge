<?php
include "../main/connectSQL.php";

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $keyword = $_POST['keyword'];

    try {
        $conn = connectDB();
        $query = "SELECT idProduct, nameProduct, cost, price, category, img FROM PRODUCT WHERE nameProduct LIKE ?";
        $stmt = $conn->prepare($query);
        $keyword = '%' . $keyword . '%';
        $stmt->bind_param('s', $keyword);
        $stmt->execute();
        $result = $stmt->get_result();

        if ($result->num_rows == 0) {
            echo json_encode([]); // Trả về mảng rỗng nếu không tìm thấy sản phẩm nào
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
