import numpy as np

a = np.array([1, 2, 3])
print(type(a))
print(type([1,2,3]))

b = np.arange(0, 10, 2)   # 步长2
print(b)

c = np.linspace(0, 1, 5)  # 等间隔5个点
print(c)


d = np.zeros((2, 3))      # 全0
print(d)


e = np.eye(4)             # 单位矩阵
print(e)