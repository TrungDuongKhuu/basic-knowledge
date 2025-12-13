import cv2
import numpy as np
import matplotlib.pyplot as plt

def histogram_equalization(image):
    # Tính histogram
    hist, bins = np.histogram(image.flatten(), 256, [0, 256])
    cdf = hist.cumsum()
    cdf_normalized = cdf * hist.max() / cdf.max()

    # Tính toán hàm biến đổi
    cdf_m = np.ma.masked_equal(cdf, 0)
    cdf_m = (cdf_m - cdf_m.min()) * 255 / (cdf_m.max() - cdf_m.min())
    cdf = np.ma.filled(cdf_m, 0).astype('uint8')

    # Ánh xạ lại các giá trị pixel theo hàm biến đổi
    img2 = cdf[image]

    return img2

# Đọc ảnh và chuyển sang ảnh xám
image = cv2.imread('your_image.jpg', 0)

# Áp dụng histogram equalization
result_image = histogram_equalization(image)

# Hiển thị ảnh gốc và ảnh sau khi cân bằng histogram
plt.figure(figsize=(10, 5))
plt.subplot(121), plt.imshow(image, cmap='gray'), plt.title('Ảnh gốc')
plt.subplot(122), plt.imshow(result_image, cmap='gray'), plt.title('Sau khi cân bằng histogram')
plt.show()


hist = cv2.calcHist([image], [0], None, [256], [0, 256])

# Vẽ histogram
plt.plot(hist, color='black')
plt.title('Biểu đồ Histogram của ảnh')
plt.xlabel('Intensities')
plt.ylabel('Tần suất')
plt.show()