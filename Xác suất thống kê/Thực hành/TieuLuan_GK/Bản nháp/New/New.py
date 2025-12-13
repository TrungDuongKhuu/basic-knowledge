import cv2
import numpy as np
import matplotlib.pyplot as plt

# Đọc ảnh nguồn và ảnh mục tiêu
source_image = cv2.imread('your_image.jpg')
target_image = cv2.imread('reference.jpg')

# Tính toán histogram của ảnh
def calculate_histogram(image):
    histogram = np.zeros((256, 256, 256))
    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            pixel = image[i, j]
            histogram[pixel[2], pixel[1], pixel[0]] += 1  # Chuyển đổi sang không gian màu BGR của OpenCV
    return histogram

# Tính CDF (Cumulative Distribution Function)
def calculate_cdf(histogram):
    cdf = histogram.cumsum()
    cdf = (cdf - cdf.min()) * 255 / (cdf.max() - cdf.min())
    return cdf.astype('uint8')

# Tính toán histogram và CDF của ảnh nguồn và ảnh mục tiêu
source_hist = calculate_histogram(source_image)
target_hist = calculate_histogram(target_image)

source_cdf = calculate_cdf(source_hist)
target_cdf = calculate_cdf(target_hist)

# Tạo bảng tương ứng (lookup table) dựa trên CDF
lut = np.zeros(256)
for i in range(256):
    lut[i] = np.argmin(np.abs(target_cdf - source_cdf[i]))

# Ánh xạ giá trị màu từ ảnh nguồn sang ảnh mới
matched_image = np.zeros_like(source_image)
for i in range(source_image.shape[0]):
    for j in range(source_image.shape[1]):
        pixel = source_image[i, j]
        matched_image[i, j] = lut[pixel[0]]

# Hiển thị ảnh và histogram
plt.figure(figsize=(15, 10))

plt.subplot(2, 3, 1)
plt.imshow(cv2.cvtColor(source_image, cv2.COLOR_BGR2RGB))
plt.title('Ảnh nguồn')

plt.subplot(2, 3, 2)
plt.imshow(cv2.cvtColor(target_image, cv2.COLOR_BGR2RGB))
plt.title('Ảnh mục tiêu')

plt.subplot(2, 3, 3)
plt.imshow(cv2.cvtColor(matched_image, cv2.COLOR_BGR2RGB))
plt.title('Ảnh kết quả')

plt.subplot(2, 3, 4)
plt.hist(source_image.flatten(), bins=256, range=(0, 256), color='blue', alpha=0.7)
plt.title('Histogram của Ảnh nguồn')

plt.subplot(2, 3, 5)
plt.hist(target_image.flatten(), bins=256, range=(0, 256), color='green', alpha=0.7)
plt.title('Histogram của Ảnh mục tiêu')

plt.subplot(2, 3, 6)
plt.hist(matched_image.flatten(), bins=256, range=(0, 256), color='red', alpha=0.7)
plt.title('Histogram của Ảnh kết quả')

plt.tight_layout()
plt.show()
