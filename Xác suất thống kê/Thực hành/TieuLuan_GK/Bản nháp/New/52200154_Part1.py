from statistics import mean 

#dữ liệu mẫu
data = [1, 2, 3, 4, 5, 6]
weights = [0.2, 0.2, 0.3, 0.3, 0.1, 0.2]

#trung bình một dãy số liệu 
print("mean(): ", mean(data))

#kết quả: Mean():  3

from statistics import fmean 

#trung bình một dãy số liệu không trọng số  
print("fmean(): ", fmean(data))
#trung bình một dãy số liệu có trọng số  
print("fmean(): ", fmean(data,weights))

#kết quả fmean():  3.0
#kết quả fmean():  2.9090909090909087

from statistics import geometric_mean 

#trung bình nhân dãy số liệu 
print("geometric_mean(): ", geometric_mean(data))

#kết quả geometric_mean():  2.6051710846973517

from statistics import harmonic_mean 

#trung bình điều hòa dãy số liệu không trọng số 
print("harmonic_mean(): ", harmonic_mean(data))
#trung bình điều hòa dãy số liệu không trọng số 
print("harmonic_mean(): ", harmonic_mean(data, weights))

#kết quả harmonic_mean():  2.18978102189781
#kết quả  harmonic_mean():  2.2222222222222223

from statistics import median 

#trung vị dãy số liệu 
print("median(): ", median(data))

#kết quả median():  3

from statistics import median_low 

#trung vị thấp dãy số liệu 
print("median_low(): ", median_low(data))

#kết quả median_low():  3

from statistics import median_high

#trung vị cao dãy số liệu 
print("median_high(): ", median_high(data))

#kết quả median_high():  4

from statistics import median_grouped

#trung vị của một dãy số liệu được phân nhóm theo interval(mặc định)
print("median_grouped(): ", median_grouped(data))
#trung vị của một dãy số liệu được phân nhóm theo interval
print("median_grouped(): ", median_grouped(data, interval= 2))

#kết quả median_grouped():  3.5
#kết quả median_grouped():  3.0

from statistics import mode 

#giá trị mode của một dãy số liệu.
print("mode(): ", mode(data))

#kết quả mode():  1

from statistics import multimode

#tất cả các giá trị mode của một dãy số liệu.
print("multimode(): ", multimode('aaaabbbbdddcccdffffggg'))

#kết quả multimode():  ['a', 'b', 'd', 'f']

from statistics import quantiles

#dữ liệu mẫu 
data1 = [122, 1, 12, 23, 44, 55, 777, 
      345, 567, 789, 234, 456, 567]

#phân vị mặc định của dãy số liệu  
print("quantiles(): ", [round(q,1) for q in quantiles(data1, n = 10)])

# kết quả quantiles():  
# [5.4, 20.8, 46.2, 95.2, 234.0, 389.4, 544.8, 609.0, 784.2]

from statistics import pstdev, mean 

#độ lệch chuẩn của mẫu dữ liệu được cung cấp
print("pstdev(): ", pstdev(data))

mu = mean(data)
#độ lệch chuẩn của mẫu dữ liệu được cung cấp
print("pstdev(): ", pstdev(data, mu))

#kết quả pstdev():  1.707825127659933
#kết quả pstdev():  1.707825127659933

from statistics import pvariance, mean 

#phương sai mẫu của mẫu dữ liệu được cung cấp
print("pvariance(): ", pvariance(data))

mu = mean(data)
#phương sai mẫu của mẫu dữ liệu được cung cấp
print("pvariance(): ", pvariance(data, mu))

#kết quả pvariance():  2.9166666666666665
#kết quả pvariance():  2.9166666666666665

from statistics import stdev, mean 

#độ lệch chuẩn của mẫu dữ liệu được cung cấp
print("stdev(): ", stdev(data))

mu = mean(data)
#độ lệch chuẩn của mẫu dữ liệu được cung cấp
print("stdev(): ", stdev(data, mu))

#kết quả stdev():  1.8708286933869707
#kết quả stdev():  1.8708286933869707

from statistics import variance, mean 

#tính phương sai của mẫu dữ liệu được cung cấp
print("variance(): ", variance(data))

mu = mean(data)
#tính phương sai của mẫu dữ liệu được cung cấp
print("variance(): ", variance(data, mu))

#kết quả variance():  3.5
#kết quả variance():  3.5

from statistics import covariance

#dữ liệu mẫu 
x = [1,2,3,4,5,6,7]
y= [4,6,7,10,12,22,2]

#độ lệch chung giữa hai tập dữ liệu 
print("covariance(): ", covariance(x,y))

#kết quả covariance():  5.166666666666667

from statistics import correlation

#dữ liệu mẫu 
x = [10,1,112,123,145,43,34]
y = [21,4,143,100,131,53,23]

#hệ số tương quan giữa hai tập dữ liệu 
print("correlation(): ", round(correlation(x,y),4))

#kết quả correlation():  0.9494

from statistics import linear_regression

#dữ liệu mẫu 
year = [1971, 1975, 1982, 1983, 1999]
x = [1, 2, 3, 4, 5]

# hồi quy tuyến tính với các tập dữ liệu
slope, intercept = linear_regression(year, x)
print("linear_regression(): ",
      round(slope * 2019 + intercept))

#kết quả linear_regression():  8
