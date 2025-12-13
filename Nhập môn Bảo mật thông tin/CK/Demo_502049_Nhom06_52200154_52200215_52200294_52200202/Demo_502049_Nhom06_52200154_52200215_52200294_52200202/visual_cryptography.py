from PIL import Image, ImageDraw
import random

def convert_to_grayscale(image):
    """Chuyển đổi ảnh thành ảnh nhị phân (đen trắng)."""
    return image.convert("1")  # Chế độ '1' cho ảnh đen trắng (1 bit per pixel)

def create_shares_from_image(image, k):
    """Tạo các share từ ảnh bí mật sử dụng phương pháp Visual Cryptography."""
    width, height = image.size

    # Tạo k share, mỗi share sẽ có kích thước gấp đôi ảnh gốc
    share_images = [Image.new('1', (width * 2, height * 2)) for _ in range(k)]

    for x in range(width):
        for y in range(height):
            pixel_value = image.getpixel((x, y))  # Lấy giá trị pixel tại (x, y)

            for i in range(k):
                # Đặt các pixel cho mỗi share
                share_images[i].putpixel((x * 2, y * 2), pixel_value)
                share_images[i].putpixel((x * 2 + 1, y * 2), 1 - pixel_value)
                share_images[i].putpixel((x * 2, y * 2 + 1), 1 - pixel_value)
                share_images[i].putpixel((x * 2 + 1, y * 2 + 1), pixel_value)

    return share_images

def save_shares(share_images, base_filename):
    """Lưu các share thành các tệp ảnh với tên được chỉ định."""
    for i, share_image in enumerate(share_images):
        share_filename = f"{base_filename}_share_{i+1}.png"
        share_image.save(share_filename)

def combine_shares_to_image(share_images):
    """Kết hợp các share lại để tái tạo lại ảnh bí mật."""
    width, height = share_images[0].size
    combined_image = Image.new("1", (width // 2, height // 2))

    for x in range(width // 2):
        for y in range(height // 2):
            combined_pixel = 0
            for i in range(len(share_images)):
                pixel_share_i = share_images[i].getpixel((2 * x, 2 * y))
                combined_pixel |= (pixel_share_i & 1)

            combined_image.putpixel((x, y), combined_pixel)

    return combined_image

def main(input_image_path, k):
    """Chương trình chính để tạo và kết hợp các share từ ảnh bí mật."""
    input_image = Image.open(input_image_path)
    grayscale_image = convert_to_grayscale(input_image)  # Chuyển ảnh thành nhị phân

    # Tạo các share từ ảnh bí mật
    share_images = create_shares_from_image(grayscale_image, k)

    # Hiển thị ảnh gốc và các share
    input_image.show(title="Original Image")
    for i, share_image in enumerate(share_images):
        share_image.show(title=f"Share {i+1}")

    # Lưu các share vào tệp
    save_shares(share_images, "secret_share")

    # Kết hợp các share lại và tái tạo lại ảnh bí mật
    reconstructed_image = combine_shares_to_image(share_images)
    reconstructed_image.show(title="Reconstructed Image")

    # Lưu ảnh tái tạo
    reconstructed_image.save("reconstructed_image.png")

# Ví dụ sử dụng
input_image_path = 'secret.png'  # Đường dẫn tới ảnh bí mật
k = 2  # Số lượng share cần tạo
main(input_image_path, k)
