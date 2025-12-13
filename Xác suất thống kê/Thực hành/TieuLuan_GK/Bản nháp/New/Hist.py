import cv2 
import numpy as np 
import matplotlib.pyplot as plt 


# đọc ảnh 
image = cv2.imread('your_image.jpg')
image = cv2.resize(image, (800,600))
cv2.imshow('original', image)

s = image.shape
# print(s)

#chuyển từ ảnh RGB sang ảnh xám 
imageGray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow('Binary', imageGray)


# tăng độ tương phản trong ảnh 
imageGray = cv2.convertScaleAbs(imageGray, alpha= 1.10, beta=-10)
cv2.imshow('Enhance', imageGray)

#đợi xem ảnh
# cv2.waitKey(0)


H = np.zeros(shape=(256,1))
# print(H)


for i in range(s[0]):
    for j in range(s[1]):
        k = imageGray[i,j]
        H[k,0] = H[k,0] + 1

# print(H)

# biểu đồ mật độ màu của ảnh
plt.plot(H)
plt.show()