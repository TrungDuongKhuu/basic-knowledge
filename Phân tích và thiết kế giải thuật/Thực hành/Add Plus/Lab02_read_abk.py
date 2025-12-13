import re
# Hàm chuyển đổi từ T(n) sang C(N)
def convert_to_C(equation):
    match = re.match(r"T\(n\)\s*=\s*(\d*)T\(n/(\d+)\)\s*\+\s*(\d*)T\(n/(\d+)\)\s*\+\s*(.+)", equation)
    if match:
        b1 = int(match.group(2))  
        a1 = int(match.group(1)) if match.group(1) else 1
        a2 = int(match.group(3)) if match.group(3) else 1
        b2 = int(match.group(4))  
        k = match.group(5)        
        
        # Tính toán a và b cho dạng C(N)
        a = a1 + a2  # Tổng số lần xuất hiện của T(n)
        b = max(b1, b2)  # Lấy max giữa các b
        
        return f"C(N) = {a}C(N/{b}) + {k.replace('n', 'N')}"
    return None

# Hàm phân tích phương trình C(N)
def parse_equation(equation):
    match = re.match(r"C\(N\)\s*=\s*(\d+)C\(N/(\d+)\)\s*([+-]?\s*(\d+|N(?:\^([\d.]+))?))?", equation)
    if match:
        a = int(match.group(1))   
        b = int(match.group(2))   
        k = match.group(3)        

        # Xác định giá trị k
        if k:
            if 'N' in k:  
                k = 1
            else:
                k = 0  
        else:
            k = 0  
        return a, b, k
    else:
      match = re.match(r"C\(N\)\s*=\s*([+-]?\s*(\d+))?\s*C\(\s*([+-]?\s*(\d+))N/([+-]?\s*(\d+))\)\s*([+-]?\s*(\d+))?", equation)
      if match:
          a_str = match.group(1)
          a = float(a_str) if a_str else 1  
          b_numerator = float(match.group(4))  
          b_denominator = float(match.group(6))  
          b = b_numerator / b_denominator  

          k_str = match.group(7)
          if k_str:
              k = 1 if 'N' in k_str else 0  
          else:
              k = 0  

          return a, b, k
    return None


# Hàm chính để xử lý phương trình
def analyze_equation(equation):
    if equation.startswith("T(n)"):
        # Nếu là phương trình T(n), chuyển đổi sang C(N)
        converted_equation = convert_to_C(equation)
        if converted_equation:
            print(f"Converted: {converted_equation}")
            return parse_equation(converted_equation)
    
    elif equation.startswith("C(N)"):
        # Nếu đã là C(N), phân tích trực tiếp
        return parse_equation(equation)
    return None

# Danh sách các chuỗi cần phân tích
equations = [
    "C(N) = 1C(N/2) + 1000",
    "C(N) = 3C(N/2) + N",
    "C(N) = 2C(N/2) + 1",
    "C(N) = 4C(N/2) + N",
    "C(N) = 9C(N/3) + N",
    "C(N) = 2C(2N/3) + 1",
    "C(N) = 3C(N/4) + N^2",
    "T(n) = T(n/3) + 2T(n/3) + n^0.5",
    "T(n) = T(n/3) + 2T(n/3) + n^2.5",
    "T(n) = T(n/3) + 2T(n/3) + n^3",
    "T(n) = T(n/3) + 2T(n/3) + 5^3",
    "T(n) = T(n/3) + 2T(n/3) + n*n"
]

for equation in equations:
    result = analyze_equation(equation)
    if result:
        print(f"Equation: {equation} -> a: {result[0]}, b: {result[1]}, k: {result[2]}")
    else:
        print(f"Equation: {equation} -> không thể phân tích")
