import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df = pd.read_csv('./data/train.csv')
flight_distance = df['Flight Distance']
# mean_dist = flight_distance.mean()
# median_dis = flight_distance.median()
# skew_distance = flight_distance.skew()
# print(mean_dist, " ", median_dis, " ", skew_distance)
#
# sns.histplot(flight_distance,kde=True, color='blue', bins=30)
# plt.axvline(mean_dist, c='r',ls='--', label=f'Mean: {mean_dist:.2f}')
# plt.axvline(median_dis,c='green', ls = '--', label=f"Median: {median_dis:.2f}")
# plt.legend()
# plt.show()

df['misgendered'] = df['Gender'].apply(lambda x: 1 if x == 'Male' else 0)
df_age_distance_corr = df[['misgendered', 'Flight Distance']].corr()
print(df_age_distance_corr)
