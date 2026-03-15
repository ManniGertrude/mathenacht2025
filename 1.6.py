import numpy as np
import matplotlib.pyplot as plt
xvals = np.linspace(start=0, stop=np.pi/8, num=int(1e4))
yvals = np.linspace(start=0, stop=np.pi/8, num=int(1e4))
X, Y = np.meshgrid(xvals, yvals)
def func(x,y):
    return np.power(np.cos(1000*x),6)-np.power(np.sin(1000*y),6)
fig, ax = plt.subplots()
ax.imshow(func(X,Y), extent=(0, np.pi/8, 0, np.pi/8))
ax.set_xlabel("x")
ax.set_ylabel("y")
plt.savefig("1.6.pdf")