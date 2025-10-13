from unittest.mock import inplace

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('./data/MS_Dhoni_ODI_record.csv')

df['opposition'] = df['opposition'].apply(lambda x: x[2:])
# convert date to date time compatible with python
df['date'] = pd.to_datetime(df['date'],dayfirst=True)
df['year'] = df['date'].dt.year.astype(int)
df['not_out'] = df['score'].apply(lambda x:1 if '*' in x else 0)
df.drop(columns='odi_number', inplace=True)
df_new = df.loc[(df['score'] != 'DNB' ) & (df['score'] != 'TDNB'), 'runs_scored':]

runs_total = df_new['runs_scored'].astype(int).sum()
balls_total = df_new['balls_faced'].astype(int).sum()

career_sr = (runs_total/balls_total)*100
print(f"{career_sr:.2f}")
innings = df_new.shape[0]
not_outs = df['not_out'].sum()
career_avg = (runs_total) / (innings - not_outs)
print(career_avg)

# print(df_new['runs_scored'].astype(int).max())
df_new['runs_scored'] = df_new['runs_scored'].astype(int)
# opp_count = df_new['opposition'].value_counts()
# plt.figure(figsize=(8,5))
# plt.bar(opp_count.index, opp_count.values, color = 'skyblue')
# plt.xticks(rotation=90)
# plt.show()
# print(df_new.info())
# sns.countplot(x='opposition',data=df)
sum_of_runs_scored = df_new.groupby('opposition')['runs_scored'].sum()
runs_scored_by_opposition = pd.DataFrame(sum_of_runs_scored).reset_index()
sorted_runs = runs_scored_by_opposition.sort_values(by='runs_scored')
opp_list = [ 'Sri Lanka', 'New Zealand', 'South Africa', 'Australia', 'Pakistan', 'England', 'West Indies']
df_filtered  = df_new[df_new['opposition'].isin(opp_list)]
# sns.barplot(x = 'opposition', y = 'runs_scored', data=sorted_runs)
# plt.bar(sorted_runs['opposition'], sorted_runs['runs_scored'])
# sns.boxplot(x = 'opposition', y='runs_scored', data=df_filtered)
# plt.title('Runs scored against different oppositions')
# plt.xticks(rotation=90)
# plt.show()
# sns.histplot(x='runs_scored',bins=15, kde=True,data=df_filtered)
corr_mat = df_new[['balls_faced', 'runs_scored']].corr()
sns.heatmap(data=corr_mat, annot=True, cmap="viridis", fmt=".2f")


plt.show()
