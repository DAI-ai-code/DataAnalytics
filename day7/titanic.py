import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, KFold, cross_val_score, cross_val_predict, ShuffleSplit
from sklearn.utils import resample
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

dff = sns.load_dataset('titanic')
df = dff[['survived', 'pclass', 'sex', 'age', 'sibsp', 'fare']].dropna()

le = LabelEncoder()
df['sex'] = le.fit_transform(df['sex'])

X = df.drop('survived', axis=1)
y = df['survived']

# Bootstrapping
print("--Bootstrapping example--")
n_iterations = 100 # number of bootstrap samples i.e. how many times to repeat
n_size = int(len(X) * 0.80) # each bootstrap sample size e.g. 80% of original data
bootstrap_scores = [] # to store accuracy of each bootstrap iteration

for i in range(n_iterations):
    # Resample with replacement
    X_resample, y_resample = resample(X, y, n_samples=n_size, random_state=i)
    #  train/test
    X_train, X_test, y_train, y_test = train_test_split(X_resample, y_resample, test_size=0.20, random_state=i)
    model = LogisticRegression(max_iter=500)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    bootstrap_scores.append(acc)
    # print(f"accuracy score for bootstrap sample {i} = {acc:.3f}")

print(f"average accuracy over {n_iterations} bootstrapped samples: {np.mean(bootstrap_scores):.3f}")

print("K FOLD VALIDATION")
kf = KFold(n_splits=5, shuffle=True, random_state=1) # 5 folds, 4 train, 1 test
kf = ShuffleSplit(n_splits=4, test_size=0.4, random_state=1) #use 40% data for test and rest to train
model = LogisticRegression(max_iter=500)

cv_scores = cross_val_score(model,X,y,cv=kf,scoring='accuracy')

print(f"Accuracy score for each fold: {cv_scores}")
print(f"Mean CV accuracy: {np.mean(cv_scores):.3f}")


