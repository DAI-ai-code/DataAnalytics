import numpy as np

arr1 = np.array([1, 2, 3, 4])
arr2 = np.zeros((2,3))

arr3 = np.ones((3, 2))

arr4 = np.eye(3)

arr5 = np.empty((2,2))

arr6 = np.full((2,2), 7)

arrs = [arr1, arr2, arr3, arr4, arr5, arr6]

for i in arrs:
    print(i)

range_arr = np.arange(0, 100, 2)
linspace_arr = np.linspace(0, 100, 2)


print(range_arr)
print(linspace_arr)
print("-------------")
rand = np.random.rand(2,3)
random_num = np.random.uniform(1,100,10)
# rand_int = np.random.randint(1,10,(2,2))
# rand_normal = np.random.randn(2,3)
# print(random_num, "\n", rand_int, "\n", rand_normal, "\n")
print(random_num)
