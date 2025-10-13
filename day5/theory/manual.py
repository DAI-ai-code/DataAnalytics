import numpy as np

commuter_times = [16,8,35,17,13,15,15,5,16,25,20,20,12,10]

data_array = np.array(commuter_times)

q1 = np.percentile(data_array, 25)
q3 = np.percentile(data_array, 75)
iqr = q3 - q1
lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr

outliers = data_array[(data_array < lower_fence) | (data_array > upper_fence)]
print(f'Q!: {q1}')
print(f'Q2: {np.median(data_array)}')
print(f'Q3: {q3}')
print(f'IQR: {iqr}')
print(f'lower fence: {lower_fence}')
print(f'upper fence: {upper_fence}')
print(f'outliers: {outliers}')