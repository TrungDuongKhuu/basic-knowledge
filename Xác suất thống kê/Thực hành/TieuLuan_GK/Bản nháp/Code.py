from statistics import fmean

# Dữ liệu mẫu
data = [1, 2, 3, 4, 5] 
weights = [0.2, 0.15, 0.3, 0.35, 0.15]

# Fast, floating point arithmetic mean
# Trung bình số học dấu phẩy động nhanh, có trọng số tùy chọn.

# Không trọng số 
print("Trung binh so hoc dau phay dong nhanh khong trong so (FMean):"
      ,fmean(data))

# Có trọng số 
print("Trung binh so hoc dau phay dong nhanh co trong so (FMean):"
      ,fmean(data, weights))



from statistics import  fmean, geometric_mean, harmonic_mean, median, median_low, median_high, median_grouped, mode, multimode, quantiles

# Geometric mean
print("Geometric mean:", geometric_mean(data))

# Harmonic mean
print("Harmonic mean:", harmonic_mean(data))

# Median
print("Median:", median(data))

# Low median
print("Low Median:", median_low(data))

# High median
print("High Median:", median_high(data))

# Median of grouped data
print("Median of Grouped Data:", median_grouped(data))

# Mode
print("Mode:", mode(data))

# Multimode
print("Multimode:", multimode(data))

# Quantiles
print("Quantiles:", quantiles(data))
