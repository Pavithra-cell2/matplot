import matplotlib.pyplot as plt

plt.subplot(2, 2, 1)
plt.plot([1, 2, 3], [10, 20, 30])
plt.title("Line Chart")

plt.subplot(2, 2, 2)
plt.bar(["A", "B", "C"], [20, 40, 30])
plt.title("Bar Chart")

plt.subplot(2, 2, 3)
plt.pie([30, 40, 30], labels=["A", "B", "C"])
plt.title("Pie Chart")

plt.subplot(2, 2, 4)
plt.hist([10, 20, 20, 30, 30, 40])
plt.title("Histogram")

plt.tight_layout()
plt.show()


