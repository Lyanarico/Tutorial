from matplotlib import pyplot as plt

#base de la casa
x1 = [1,5,5,1,1]
y1 = [1,1,4,4,1]

#techo de la casa
x2 = [1,3,5]
y2 = [4,6,4]

plt.plot(x1, y1)
plt.plot(x2, y2)

plt.grid(True)
plt.title("Casa con 4 listas")
plt.show()