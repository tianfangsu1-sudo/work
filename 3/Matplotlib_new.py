import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 18, 20]

# 折线图

#marker	说明
# "o"	圆圈
# "s"	方块 (square)
# "^"	上三角形
# "v"	下三角形
# "*"	星号
# "+"	加号
# "x"	叉号
# "d"	菱形
# plt.plot(x, y, marker="o")
# plt.title("Line Plot")
# plt.show()

# 柱状图
# plt.bar(x, y)
# plt.title("Bar Chart")
# plt.show()

# # 直方图 区间频数
# plt.hist(y, bins=5)
# plt.title("Histogram")
# plt.show()

# 散点图
plt.scatter(x, y)
plt.title("Scatter Plot")
plt.show()
