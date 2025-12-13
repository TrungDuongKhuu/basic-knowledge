import cv2
import numpy as np
import matplotlib.pyplot as plt

# Đọc ảnh và chuyển sang xám
image = cv2.imread("your_image.jpg", cv2.IMREAD_GRAYSCALE)
reference = cv2.imread("reference.jpg", cv2.IMREAD_GRAYSCALE)

# Hàm tính Histogram 
def Hist(image):
    H = np.zeros(shape=(256,1))
    s = image.shape
    for i in range(s[0]):
        for j in range(s[1]):
            k = image[i,j]
            H[k,0] = H[k,0] + 1
    # print(H)
    return H

def Matching(image, ref):
    #histogram của ảnh đầu vào và ảnh tham chiếu.
    hist_image = Hist(image)
    hist_ref = Hist(ref)
    
    # hàm phân phối tích lũy (CDF - Cumulative Distribution Function) cho cả hai histogram và 
    # chuẩn hóa chúng để nằm trong khoảng từ 0 đến 255.
    cdf_image = np.cumsum(hist_image)
    cdf_image = (cdf_image - cdf_image.min()) / (cdf_image.max() - cdf_image.min()) * 255

    cdf_ref = np.cumsum(hist_ref)
    cdf_ref = (cdf_ref - cdf_ref.min()) / (cdf_ref.max() - cdf_ref.min()) * 255
    
    #Lưu kích thước ban đầu của ảnh và chuyển cả ảnh đầu vào và 
    # ảnh tham chiếu thành mảng một chiều (flattened array) để dễ dàng thao tác.
    oldshape = image.shape
    image = image.ravel()
    ref = ref.ravel()

    # Lấy các giá trị pixel duy nhất và 
    # chỉ số tương ứng và số lần xuất hiện cho cả hai ảnh
    source_values, source_bin_indices, source_counts = np.unique(image, return_inverse=True, return_counts=True)
    ref_values, ref_counts = np.unique(ref, return_counts=True)

    #Tính toán hàm phân phối tích lũy kinh nghiệm cho ảnh nguồn và ảnh mẫu (ánh xạ giá trị pixel --> phân vị)
    source_cdf  = np.cumsum(source_counts).astype(float)
    source_cdf  /= source_cdf [-1]
    ref_cdf  = np.cumsum(ref_counts).astype(float)
    ref_cdf  /= ref_cdf [-1]

    # Nội suy tuyến tính để tìm các giá trị pixel trong ảnh tham chiếu tương ứng nhất với các phân vị trong ảnh đầu vào
    inter_ref_values  = np.interp(source_cdf , ref_cdf , ref_values)
    transformed_image = inter_ref_values [source_bin_indices].reshape(oldshape)

    return transformed_image

# trình bày histogram matching
matched_image = Matching(image, reference)

# trình bày kết quả ra màn hình 
plt.figure(figsize=(15, 10))

# Ảnh đầu vào 
plt.subplot(2, 3, 1)
plt.imshow(image, cmap='gray')
plt.title('Input Picture')
# Ảnh tham chiếu
plt.subplot(2, 3, 2)
plt.imshow(reference, cmap='gray')
plt.title('Reference Picture')
# Ảnh kết quả
plt.subplot(2, 3, 3)
plt.imshow(matched_image, cmap='gray')
plt.title('Matched Picture')

# Đồ thị ảnh đầu vào 
plt.subplot(2, 3, 4)
plt.hist(image.flatten(), bins=256, range=(0, 256), color='blue', alpha=0.7)
plt.title('Histogram of Input Picture')
# Đồ thị ảnh tham chiếu
plt.subplot(2, 3, 5)
plt.hist(reference.flatten(), bins=256, range=(0, 256), color='green', alpha=0.7)
plt.title('Histogram of Reference Picture')
# Đồ thị ảnh kết quả
plt.subplot(2, 3, 6)
plt.hist(matched_image.flatten(), bins=256, range=(0, 256), color='red', alpha=0.7)
plt.title('Histogram of Matched Picture')

plt.tight_layout()
plt.show()
