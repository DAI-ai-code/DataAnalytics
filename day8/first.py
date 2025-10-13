import pandas as pd
import numpy as np

df15 = pd.read_csv('./data/marathon_results_2015.csv')
df16 = pd.read_csv('./data/marathon_results_2016.csv')
df17 = pd.read_csv('./data/marathon_results_2017.csv')

df = pd.concat([df15, df16,df17])
df.drop(['Unnamed: 0', 'Unnamed: 9', 'Unnamed: 8'], axis=1, inplace=True)
org_row = len(df)

# perform simple random
sample_df = df.sample(frac=0.1, random_state=42)
simple_sample_row = len(sample_df)


# Systematic Sampling
sample_df_2 = df.iloc[::7,:]
sys_sample_row = len(sample_df_2)

# Stratified Sampling
total_males = len(df[df['M/F'] == 'M'])
total_females = len(df[df['M/F'] == 'F'])
sample_all = int(0.1 * org_row)
sample_male = int(0.1 * total_males)
sample_female = int(0.1 * total_females)

strat_males = df[df['M/F'] == 'M'].sample(n = sample_male, random_state=42)
strat_females = df[df['M/F'] == 'F'].sample(n = sample_female, random_state=42)
strat_sample = pd.concat([strat_males,strat_females])


# cluster sampling
original_row = len(df)

unique_countries = df['Country'].unique()
num_countries = len(unique_countries)

# selecting half of countries randomly
# np.random.seed(42)
# choice() in numpy.random generates a random sample from an array
selected_countries = np.random.choice(unique_countries, size=num_countries//5, replace=False)
# replace = false prevents duplication
print(selected_countries)

cluster_sample = df[df['Country'].isin(selected_countries)]
cluster_row = len(cluster_sample)


print("ORIGINAL \n",df)
print("SIMPLE SAMPLE \n",sample_df)
print("SYSTEMATIC RANDOM SAMPLE \n", sample_df_2)
print("STRATIFIED SAMPLE \n", strat_sample )
print("CLUSTER SAMPLE \n", cluster_sample )

print(f'Number of rows in original: {org_row}')
print(f"Number of rows in sample: {simple_sample_row}")
print(f"Number of rows in System sample: {sys_sample_row}")
print(f"Number of rows in start males: {sample_male}")
print(f"Number of rows in start female: {sample_female}")
print(f"Number of rows in cluster sample: {cluster_row}")


