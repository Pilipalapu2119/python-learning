# plot_demo.py
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y)
plt.title("My First Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.savefig("plot.png")    # cs50.dev 可能没法直接显示图，保存成文件
print("图片已保存")
