import pandas as pd
import numpy as np 
def count(data):
    count = 0
    for x in data:
        count = count + 1
    return count

#Ex 1
print("Ex 1: ")
data = pd.read_csv("iris.csv", delimiter=',')
data_df = pd.DataFrame(data)
print(data_df.head(5))
form = {'sepal_length': [count(data_df.iloc[:,0]), 
                         np.mean(data_df.iloc[:,0]),
                         np.std(data_df.iloc[:,0]),
                         np.max(data_df.iloc[:,0]),
                         np.min(data_df.iloc[:,0])],
        'sepal_width': [count(data_df.iloc[:,1]), 
                         np.mean(data_df.iloc[:,1]),
                         np.std(data_df.iloc[:,1]),
                         np.max(data_df.iloc[:,1]),
                         np.min(data_df.iloc[:,1])],
        'petal_length': [count(data_df.iloc[:,2]), 
                         np.mean(data_df.iloc[:,2]),
                         np.std(data_df.iloc[:,2]),
                         np.max(data_df.iloc[:,2]),
                         np.min(data_df.iloc[:,2])],
        'petal_width': [count(data_df.iloc[:,3]), 
                         np.mean(data_df.iloc[:,3]),
                         np.std(data_df.iloc[:,3]),
                         np.max(data_df.iloc[:,3]),
                         np.min(data_df.iloc[:,3])]}

df = pd.DataFrame(form, index = ["count", "mean", "std", "min", "max"])
print(df)


#Ex 2
print("Ex 2: ")
data_2 = pd.read_csv("population.csv", delimiter=',')
data2_df = pd.DataFrame(data_2)

print(data2_df.head(5))

summary_table = data2_df.groupby(['Country Name']).agg(
    mean=('Value', 'mean'),
    std=('Value', 'std'),
    max=('Value', 'max'),
    min=('Value', 'min')
).reset_index()

df = pd.DataFrame(summary_table)
print(df)

