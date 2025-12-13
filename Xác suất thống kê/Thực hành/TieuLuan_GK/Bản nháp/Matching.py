import cv2
import numpy as np
import matplotlib.pyplot as plt

# Đọc ảnh gốc và ảnh mục tiêu
img = cv2.imread('input_image.jpg', 0)  # Đọc ảnh xám
target = cv2.imread('target_image.jpg', 0)  # Đọc ảnh xám mục tiêu

# Tính toán histogram của ảnh gốc và ảnh mục tiêu
hist_img, bins_img = np.histogram(img.flatten(), 256, [0, 256])
hist_target, bins_target = np.histogram(target.flatten(), 256, [0, 256])

# Tạo hàm ánh xạ
cdf_img = hist_img.cumsum()
cdf_img = (cdf_img - cdf_img.min()) * 255 / (cdf_img.max() - cdf_img.min())
cdf_target = hist_target.cumsum()
cdf_target = (cdf_target - cdf_target.min()) * 255 / (cdf_target.max() - cdf_target.min())

# Ánh xạ các giá trị pixel
img_matched = np.interp(img.flatten(), bins_img[:-1], cdf_img).reshape(img.shape)

# Hiển thị ảnh gốc và ảnh đã match histogram
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title('Ảnh gốc')
plt.imshow(img, cmap='gray')

plt.subplot(1, 2, 2)
plt.title('Ảnh đã match histogram')
plt.imshow(img_matched, cmap='gray')

plt.tight_layout()
plt.show()
