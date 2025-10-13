import seaborn as sns
import pandas as pd
import numpy as np

df = sns.load_dataset('titanic')[['sex', 'survived']]
total_passengers = len(df)
print(f'total passengers: {total_passengers}')

# dataframes
df_female = df[df['sex'] == 'female']
df_male = df[df['sex'] == 'male']
df_survived = df[df['survived'] == 1]
df_kicked_bucket = df[df['survived'] == 0]
df_female_and_survived = df[(df['sex'] == 'female') & (df['survived'] == 1)]
df_female_and_kicked_bucket = df[(df['sex'] == 'female') & (df['survived'] == 0)]
df_male_and_survived = df[(df['sex'] == 'male') & (df['survived'] == 1)]
df_male_and_kicked_bucket = df[(df['sex'] == 'male') & (df['survived'] == 0)]


#marginal probability for gender
p_female = len(df_female)/total_passengers
p_male = len(df_male)/total_passengers
# marginal probability for survival
p_survived = len(df[df['survived'] == 1])/total_passengers
p_kicked_bucket = len(df[df['survived'] == 0])/total_passengers
print('================================Marginal probabilities=================================')
print(f"probability of male: {p_male}")
print(f"probability of female: {p_female}")
print(f"probability of survived: {p_survived}")
print(f"probability of kicked the bucked: {p_kicked_bucket}")

# joint probability


p_female_and_survived = len(df_female_and_survived)/total_passengers
p_female_and_kicked_bucket = len(df_female_and_kicked_bucket)/total_passengers
p_male_and_survived = len(df_male_and_survived)/total_passengers
p_male_and_kicked_bucket = len(df_male_and_kicked_bucket)/total_passengers
print('\n')
print('================================Joint probabilities=================================')
print(f"probability of male and survived: {p_male_and_survived}")
print(f"probability of female and survived: {p_female_and_survived}")
print(f"probability of male and kicked the bucket: {p_male_and_kicked_bucket}")
print(f"probability of female and kicked the bucked: {p_female_and_kicked_bucket}")

# conditional probability
p_female_given_survived = len(df_female_and_survived)/len(df_survived)
p_female_given_kicked_bucket = len(df_female_and_kicked_bucket)/len(df_kicked_bucket)
p_male_given_survived = len(df_male_and_survived)/len(df_survived)
p_male_given_kicked_bucket = len(df_male_and_kicked_bucket)/len(df_kicked_bucket)
p_survived_given_female = len(df_female_and_survived)/len(df_female)
p_kicked_bucket_given_female = len(df_female_and_kicked_bucket)/len(df_female)
p_survived_given_male = len(df_male_and_survived)/len(df_male)
p_kicked_bucket_given_male = len(df_male_and_kicked_bucket)/len(df_male)
print('\n')
print('================================Conditional probabilities=================================')
print(f"probability of male given survived: {p_male_given_survived}")
print(f"probability of female given survived: {p_female_given_survived}")
print(f"probability of male given kicked the bucket: {p_male_given_kicked_bucket}")
print(f"probability of female given kicked the bucked: {p_female_given_kicked_bucket}")
print(f"probability of survived given male: {p_survived_given_male}")
print(f"probability of survived given female: {p_survived_given_female}")
print(f"probability of kicked bucket given male: {p_kicked_bucket_given_male}")
print(f"probability of kicked bucket given female: {p_kicked_bucket_given_female}")
