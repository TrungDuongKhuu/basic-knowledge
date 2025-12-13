def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def mod_inverse(a, n):
    gcd, x, y = extended_gcd(a, n)
    if gcd != 1:
        return None  # Không tồn tại nghịch đảo nếu GCD(a, n) != 1
    else:
        return x % n

# Nhập dữ liệu từ bàn phím
a = int(input("Nhập số a: "))
n = int(input("Nhập số n: "))

inverse = mod_inverse(a, n)
if inverse is not None:
    print(f"Số nghịch đảo của {a} modulo {n} là {inverse}")
else:
    print(f"{a} không có nghịch đảo modulo {n}")





