import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, KFold, cross_val_score, cross_val_predict, ShuffleSplit
from sklearn.utils import resample
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import LabelEncoder
from imblearn.over_sampling import SMOTE

dff = sns.load_dataset('titanic')
df = dff[['survived', 'pclass', 'sex', 'age', 'sibsp', 'fare']].dropna()

le = LabelEncoder()
df['sex'] = le.fit_transform(df['sex'])

X = df.drop('survived', axis=1)
y = df['survived']

print('Class distribution before SMOTE: ', y.value_counts())
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
smote = SMOTE(random_state=42)
X_train_res, y_train_res = smote.fit_resample(X_train, y_train)
print('Class distribution before SMOTE: ', pd.Series(y_train_res).value_counts())
