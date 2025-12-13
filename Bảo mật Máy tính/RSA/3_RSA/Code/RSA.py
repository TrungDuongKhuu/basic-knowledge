import rsa
import os

# Đường dẫn tới thư mục và các file lưu trữ khóa
base_directory = 'RSA'
PUBLIC_KEY_FILE = os.path.join(base_directory, 'public_keys.pem')
PRIVATE_KEY_FILE = os.path.join(base_directory, 'private_keys.pem')

# Hàm kiểm tra và tạo thư mục nếu chưa tồn tại
def ensure_directory_exists():
    if not os.path.exists(base_directory):
        os.makedirs(base_directory)
    print("Directory checked and/or created.")

# Hàm tạo cặp khóa RSA và lưu vào file
def generate_keys():
    ensure_directory_exists()
    (public_key, private_key) = rsa.newkeys(2048)  # Tạo cặp khóa RSA 2048-bit
    # Lưu khóa công khai vào file
    with open(PUBLIC_KEY_FILE, 'wb') as f:
        f.write(public_key.save_pkcs1('PEM'))
    # Lưu khóa bí mật vào file
    with open(PRIVATE_KEY_FILE, 'wb') as f:
        f.write(private_key.save_pkcs1('PEM'))

# Hàm tải khóa từ file
def load_keys():
    # Đọc khóa công khai từ file
    with open(PUBLIC_KEY_FILE, 'rb') as f:
        public_key = rsa.PublicKey.load_pkcs1(f.read())
    # Đọc khóa bí mật từ file
    with open(PRIVATE_KEY_FILE, 'rb') as f:
        private_key = rsa.PrivateKey.load_pkcs1(f.read())
    return private_key, public_key

# Hàm mã hóa một thông điệp bằng khóa công khai
def encrypt(message, key):
    message_bytes = message.encode('utf-8')  # Chuyển đổi thông điệp thành bytes
    return rsa.encrypt(message_bytes, key)  # Mã hóa thông điệp

# Hàm giải mã một ciphertext bằng khóa bí mật
def decrypt(ciphertext, key):
    try:
        message_bytes = rsa.decrypt(ciphertext, key)  # Giải mã ciphertext
        message = message_bytes.decode('utf-8')  # Chuyển đổi bytes thành thông điệp
        return message
    except rsa.DecryptionError:
        return "Decryption error: Incorrect key"  # Xử lý lỗi nếu giải mã không thành công

# Hàm tạo chữ ký số cho thông điệp
def sign(message, key):
    # Chuyển đổi thông điệp thành bytes
    message_bytes = message.encode('utf-8')  
    # Tạo chữ ký số với thuật toán SHA-256
    signature = rsa.sign(message_bytes, key, 'SHA-256')  
    
    return signature

# Hàm xác minh chữ ký số
def verify(message, signature, key):
    message_bytes = message.encode('utf-8')  # Chuyển đổi thông điệp thành bytes
    try:
        rsa.verify(message_bytes, signature, key)  # Xác minh chữ ký số
        return True
    except rsa.VerificationError:
        return False  # Trả về False nếu chữ ký không hợp lệ

# Tạo cặp khóa và tải khóa
generate_keys()
private_key, public_key = load_keys()

# Nhập thông điệp từ người dùng
message = input('Enter message: ')
ciphertext = encrypt(message, public_key)  # Mã hóa thông điệp
signature = sign(message, private_key)  # Tạo chữ ký số
plaintext = decrypt(ciphertext, private_key)  # Giải mã thông điệp

# In kết quả ra màn hình
print(f'Ciphertext:\n{ciphertext}')
print(f'Signature:\n{signature}')
if plaintext:
    print(f'Plaintext:\n{plaintext}')
else:
    print('Decryption error.')
