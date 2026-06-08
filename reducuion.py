from matplotlib import pyplot as plt

#base de la casa
x1 = [1,5,5,1,1]
y1 = [1,1,4,4,1]

#techo de la casa
x2 = [1,3,5]
y2 = [4,6,4]

#Reducion que este en el rango de 0 a 1
factor = 0.5


x1a = [i*factor for i in x1]
y1a = [i*factor for i in y1]

x2a = [i*factor for i in x2]
y2a = [i*factor for i in y2]


plt.plot(x1a, y1a)
plt.plot(x2a, y2a)

plt.grid(True)
plt.title("Casa Reduccion")
plt.show()