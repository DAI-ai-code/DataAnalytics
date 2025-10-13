import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('../data/MS_Dhoni_ODI_record.csv')

# print(df.head())
# print(df.tail())
# print(df.info())

# remove v
df['opposition'] = df['opposition'].apply(lambda x: x[2:])
# convert date to date time compatible with python
df['date'] = pd.to_datetime(df['date'],dayfirst=True)
df['year'] = df['date'].dt.year.astype(int)
df['not_out'] = df['score'].apply(lambda x:1 if '*' in x else 0)
print(df['not_out'])
df.drop(columns='odi_number', inplace=True)
# no = df.not_out.value_counts()
#
# plt.bar(no.index.astype(str), no.values)
# plt.title('Distribution of 0s and 1s')
# plt.show()
df_new = df.loc[(df['score'] != 'DNB' ) & (df['score'] != 'TDNB'), 'runs_scored':]
print(df_new)