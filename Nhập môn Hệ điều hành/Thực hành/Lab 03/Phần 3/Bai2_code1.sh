#!/usr/bin/env bash
set -Eeuo pipefail

# Thông tin sinh viên
SV_NAME="Khuu Trung Duong"
SV_ID="52200154"
echo "Sinh vien: $SV_NAME - MSSV: $SV_ID"
echo "====================================="

# --- Tạo mảng ---
IndexedArray=(red yellow green)
echo "Mảng ban đầu: ${IndexedArray[@]}"
echo "-------------------------------------"

# --- Thêm phần tử 'blue' ---
IndexedArray+=("blue")
echo "Mảng sau khi thêm 'blue': ${IndexedArray[@]}"
echo "-------------------------------------"

# --- In tổng số phần tử, phần tử đầu và cuối ---
echo "Tổng số phần tử: ${#IndexedArray[@]}"
echo "Phần tử đầu: ${IndexedArray[0]}"
echo "Phần tử cuối: ${IndexedArray[-1]}"
echo "-------------------------------------"

# --- Nhập giá trị thay thế cho 'red' ---
read -rp "Nhap gia tri thay the cho 'red': " user_value
echo "-------------------------------------"

# --- Duyệt mảng, in cả giá trị ban đầu và giá trị đã thay ---
echo "Mảng ban đầu: ${IndexedArray[@]}"
echo "Mảng sau khi thay 'red' khi in (không sửa mảng gốc):"
for item in "${IndexedArray[@]}"; do
    if [[ "$item" == "red" ]]; then
        echo -n "$user_value "
    else
        echo -n "$item "
    fi
done
echo ""
echo "-------------------------------------"

# --- Demo thay thế chuỗi trong biến riêng ---
x="APPLE and LIME"
y="CHERRY"
echo "x = $x"
echo "y = $y"
echo "Thay the trong bien: ${x/APPLE/$y}"
echo "====================================="
