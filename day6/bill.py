import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('./data/Billionaires Statistics Dataset.csv')
dfm = df[df.gender == '']
dcorr = df[['gender','finalWorth']].corr()

sns.heatmap(dcorr,annot=True, cmap='coolwarm')
plt.show()
