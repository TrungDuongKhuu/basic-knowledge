import cv2
import matplotlib.pyplot as plt
import numpy as np

# Đọc ảnh xám
image = cv2.imread('your_image.jpg', 0)

# Tính histogram của ảnh gốc
hist_before = cv2.calcHist([image], [0], None, [256], [0, 256])

# Cân bằng histogram
equalized_image = cv2.equalizeHist(image)

# Tính histogram của ảnh sau khi cân bằng
hist_after = cv2.calcHist([equalized_image], [0], None, [256], [0, 256])

# Vẽ biểu đồ phân bố histogram trước và sau khi cân bằng
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title('Ảnh sau khi cân bằng histogram')
plt.imshow(equalized_image, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.plot(hist_after, color='red')
plt.title('Histogram sau khi cân bằng')
plt.xlabel('Intensities')
plt.ylabel('Tần suất')

plt.tight_layout()
plt.show()

# Hiển thị ảnh gốc và ảnh đã cân bằng histogram
