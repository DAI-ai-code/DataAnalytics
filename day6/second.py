import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

d = pd.read_csv('./data/500_Person_Gender_Height_Weight_Index.csv')

dm = d[d.Gender == 'Male']
df = d[d.Gender == 'Female']

d_corr = d[['Height', 'Weight']].corr()
df_corr = df[['Height', 'Weight']].corr()
dm_corr = dm[['Height', 'Weight']].corr()

fig, axes = plt.subplots(1, 3, figsize=(18,6))

axes[0].scatter(d['Weight'], d['Height'], label='Overall')

axes[1].scatter(dm['Weight'], dm['Height'], label='Male')

axes[2].scatter(df['Weight'], df['Height'], label='Female')

plt.show()

sns.heatmap(dm_corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.show()