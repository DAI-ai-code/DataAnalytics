import pandas as pd
import numpy as np

# np.random.seed(np.random.randint(1, 100))
# scores = np.random.randint(0, 101, (5, 3))
# matches = ['Match 1', 'Match 2', 'Match 3']
# players = ['Virat', 'Rohit', 'MS Dhoni', 'KL Rahul', 'Shreyas Iyer']
#
# df = pd.DataFrame(data=scores, index=players, columns=matches)

dff = pd.read_csv('../data/tips.csv')
dff_new = dff.groupby(['gender','day'])
print(dff_new.groups)
dff_agg = dff_new.agg({'tip': ['mean','max']}).reset_index()
print(dff_agg)