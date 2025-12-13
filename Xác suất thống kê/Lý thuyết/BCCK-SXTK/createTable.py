import pandas as pd
import numpy as np

# Tạo DataFrame 
np.random.seed(42)
num_people = 65
stt = list(range(1, num_people + 1))
gender = np.random.choice(['M', 'W'], size=num_people)
salary = np.random.randint(30, 200, size=num_people)
data = {'STT': stt, 'Giới tính': gender, 'Tiền lương': salary}
df = pd.DataFrame(data)

# Tên tệp Excel bạn muốn tạo
excel_file_path = 'output_data.xlsx'

# Ghi DataFrame vào tệp Excel
df.to_excel(excel_file_path, index=False)

print(f'Dữ liệu đã được ghi vào tệp Excel: {excel_file_path}')


