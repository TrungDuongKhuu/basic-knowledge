import pandas as pd

def process_excel(file_path, output_file):
    # Đọc file Excel
    df = pd.read_excel(file_path)
    
    # Tạo một tập hợp để lưu trữ các cặp đỉnh - cạnh đã được ghi
    unique_edges = set()
    
    # Mở file mới để ghi kết quả
    with open(output_file, 'w') as f:
        for index, row in df.iterrows():
            dinh = row.iloc[0]
            canh_str = row.iloc[1]
            
            # Kiểm tra và chuyển đổi giá trị không phải là chuỗi
            if pd.isna(canh_str):
                canh_str = ''
            else:
                canh_str = str(canh_str)
            
            if canh_str:  # Nếu có các cạnh
                canh_list = canh_str.split(',')
                for canh in canh_list:
                    canh = canh.strip()  # Xóa khoảng trắng thừa
                    if canh:  # Kiểm tra nếu canh không rỗng
                        edge = f"{dinh} - {canh}"
                        reverse_edge = f"{canh} - {dinh}"
                        
                        # Chỉ ghi nếu cặp đỉnh - cạnh hoặc cạnh - đỉnh chưa có trong tập hợp
                        if edge not in unique_edges and reverse_edge not in unique_edges:
                            f.write(f"{edge}\n")
                            unique_edges.add(edge)
            else:
                # Ghi đỉnh nếu không có cạnh
                f.write(f"{dinh}\n")

# Sử dụng hàm
process_excel('Graph.xlsx', 'output.txt')
