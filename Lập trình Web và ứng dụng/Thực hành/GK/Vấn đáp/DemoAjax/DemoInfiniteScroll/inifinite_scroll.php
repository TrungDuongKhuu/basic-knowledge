<?php
// Bao gồm tệp chứa hàm kết nối cơ sở dữ liệu
include "../main/connectSQL.php";

// Kiểm tra nếu phương thức yêu cầu là POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {

    // Lấy số trang từ yêu cầu POST và chuyển đổi thành số nguyên
    $page = intval($_POST['page']);
    // Đặt số sản phẩm hiển thị trên mỗi trang
    $limit = 5; // Số sản phẩm mỗi trang
    // Tính toán offset cho truy vấn SQL
    $offset = ($page - 1) * $limit;

    try {
        // Kết nối đến cơ sở dữ liệu bằng hàm connectDB()
        $conn = connectDB();
        // Truy vấn SQL để chọn chi tiết sản phẩm với phân trang
        $query = "SELECT idProduct, nameProduct, cost, price, category, img FROM PRODUCT LIMIT ?, ?";
        // Chuẩn bị câu lệnh SQL
        $stmt = $conn->prepare($query);
        // Gán giá trị cho các tham số offset và limit trong câu truy vấn SQL
        $stmt->bind_param('ii', $offset, $limit);
         // Thực thi câu lệnh SQL
        $stmt->execute();
        // Lấy kết quả từ câu lệnh đã thực thi
        $result = $stmt->get_result();

        // Kiểm tra nếu kết quả trống (không còn sản phẩm để hiển thị)
        if ($result->num_rows == 0) {
            echo json_encode([]); // Trả về mảng rỗng nếu không còn sản phẩm
            exit();
        }

        // Khởi tạo một mảng để lưu trữ các sản phẩm lấy được
        $results = array();
        // Lấy từng hàng từ kết quả và lưu vào mảng kết quả
        while ($row = $result->fetch_assoc()) {
            $results[] = $row; // Thêm chi tiết sản phẩm vào mảng kết quả
        }
        // Mã hóa mảng kết quả thành chuỗi JSON và xuất ra
        echo json_encode($results);
        exit();

    } catch (Exception $e) {
        // Xuất ra thông báo lỗi dưới dạng chuỗi JSON nếu có ngoại lệ xảy ra
        echo json_encode(["Lỗi kết nối, không thể tải sản phẩm"]);
        exit();
    }
}
?>
