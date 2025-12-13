#!/usr/bin/env bash
set -Eeuo pipefail

# Student: Khuu Trung Duong | MSSV: 52200154
echo "Sinh vien: Khuu Trung Duong - 52200154"

# --- echo với biến & quote ---
var="TDTU"
echo "Hello $var"   # in ra giá trị biến
echo 'Hello $var'   # in literal $var

# --- read nhập từ bàn phím ---
read -rp "Nhap tuoi: " age
echo "Ban vua nhap tuoi = $age"

# --- mảng, chỉ số mảng, độ dài mảng ---
IndexedArray=(red yellow green)
echo "Phan tu thu 0: ${IndexedArray[0]}"
echo "Tong so phan tu: ${#IndexedArray[@]}"

# --- gán biến & độ dài chuỗi ---
grade=10
mystring="TDTU"
i=${#mystring}
echo "grade=$grade do dai mystring=$i"

# --- here-string + cut lấy cột thứ 5 ---
f5=$(cut -d , -f 5 <<< "A,B,C,D,5005")
echo "Cot thu 5: $f5"

# --- expr substr: lấy 6 ký tự từ vị trí 4 ---
sub=$(expr substr "123HiTDTU456" 4 6)
echo "substr(4,6) = $sub"

# --- thay thế chuỗi với parameter expansion ---
x="APPLE and LIME"
y="CHERRY"
echo "Thay the: ${x/APPLE/"$y"}"

# --- sleep & wait (chạy nền) ---
sleep 2 & # chạy nền
pid=$!
echo "Dang doi tien trinh PID=$pid ..."
wait "$pid"
echo "Da doi xong PID=$pid. Tiep tuc."
