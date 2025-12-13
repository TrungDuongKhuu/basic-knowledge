#!/usr/bin/env python3
import sys

for line in sys.stdin:
    try:
        line = line.strip()
        if not line:
            continue
        # Bỏ qua dòng tiêu đề
        if line.startswith("Name") or "WHO Region" in line:
            continue

        # Tách dòng theo ký tự tab (TSV)
        fields = line.split("\t")
        if len(fields) < 8:
            # Không ghi log lỗi trên stderr để tránh gây lỗi trong Hadoop Streaming
            continue

        country = fields[0].strip()
        # Chuẩn hóa trường region: chuyển thành chữ thường và thay dấu '-' thành khoảng trắng
        region = fields[1].strip().lower().replace("-", " ")
        # Kiểm tra xem region có phải là "south east asia" hoặc "southeast asia" không
        if region != "south east asia" and region != "southeast asia":
            continue

        # Lấy cột "Deaths - cumulative total" (index 7); loại bỏ dấu phẩy nếu có
        deaths_str = fields[7].strip().replace(",", "")
        try:
            deaths = int(float(deaths_str))
        except ValueError:
            deaths = 0

        # In ra cặp key-value: country \t deaths
        print(f"{country}\t{deaths}")
        sys.stdout.flush()
    except Exception:
        # Nếu có lỗi, không ghi gì ra stderr để tránh làm gián đoạn job
        continue




