from matplotlib import pyplot as plt
import numpy as np

#base de la casa
x1 = [1,5,5,1,1]
y1 = [1,1,4,4,1]

#techo de la casa
x2 = [1,3,5]
y2 = [4,6,4]

#Angulo = 45 grados 
angulo=0
rad=np.radians(angulo)

def rotar(x,y):
    xr = []
    yr = []
    
    for i in range(len(x)):
        nuevo_x = x[i]*np.cos(rad)-y[i]*np.sin(rad)
        nuevo_y = x[i]*np.sin(rad)+y[i]*np.cos(rad)
        
        xr.append(nuevo_x)
        yr.append(nuevo_y)
    return xr,yr

x1r, y1r = rotar(x1,y1)

x2r,y2r = rotar(x2,y2)
        
plt.plot(x1r, y1r)
plt.plot(x2r, y2r)

plt.grid(True)
plt.title("Casa rotada 45 grados ")
plt.show()