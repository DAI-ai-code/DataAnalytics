import numpy as np
import pandas as pd
# # arr = np.arange(0,9)
# # arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# # arr2 = arr[:4]
# # arr2[:] = 99
# # print(arr2)
# # print(arr)
#
# myindex = ['USA','Canada','England']
# year = [1776,1867,1821]
#
# a = pd.Series(data=year, index=myindex)
# myindex = ['Pak','Canada','England']
# year = [1947,1867,1821]
# b = pd.Series(data=year, index=myindex)
# print(a + b)
# ran_data = np.random.randint(0,100,4)
# names = ['aali','aksk', 'dfwef','erwe']
# print(pd.Series(ran_data,names))
# my = {1:"a", 2:"b", 3:"c"}
# print(pd.Series(my))
#
#
# np.random.seed(42)
# myd = np.random.randint(0,101,(4,3))
# indx = ['a','b','c','d']
# col = ['aa',"bb","cc"]
# print(pd.DataFrame(data=myd, index=indx, columns=col))
# # print(myd)

df = pd.read_csv('./data/tips.csv')
print(df.describe())

print(df.total_bill)
print(df[['total_bill','tip']])
df["percentage_tips"] = 100 * df['tip']/df['total_bill']
print(df.percentage_tips)
print(df)
df.drop("percentage_tips",axis=1)
print(df)
