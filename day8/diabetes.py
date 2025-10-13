import pandas as pd

# df = pd.read_excel('./data/diabetes.xls',engine='calamine', sheet_name=0)
df = pd.read_csv('./data/diabetis.csv')
total = len(df['BMI'])
bmi_25_above = len(df[df['BMI']>=25])
glucose_110_above = len(df[df['Glucose']>110])

bmi_25_and_glucose_110 = len((df[(df['BMI']>=25) & (df['Glucose']>110)]))

# Marginal
p_bmi_marginal = bmi_25_above/total
p_glucose_marginal = glucose_110_above/total

# Joint
# Probablitiy that person's BMI>=25 and has glucose:
p_bmi_25_and_glucose_110 = bmi_25_and_glucose_110/total

# Conditional: prob that person's glucose levels are > 110 given that the person's bm >=25
# x = df[df[]]
