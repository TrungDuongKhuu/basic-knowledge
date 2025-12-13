<?php
    include "../main/connectSQL.php";
    $process = $_POST['process'];

    if($process === "load") {
        load();
    }
    function load() {
        try {
            $conn = connectDB();
            $query = "SELECT idProduct, nameProduct, cost, price, category, img FROM PRODUCT";
            $stmt = $conn->prepare($query);
            $stmt->execute();
            $result = $stmt->get_result();

            // Kiểm tra xem có kết quả trả về không
            if ($result->num_rows == 0) {
                echo json_encode(["Chưa tồn tại sản phẩm nào trong hệ thống"]);
                exit();
            }

            // Lưu tất cả sản phẩm vào mảng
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