import numpy as np
import matplotlib.pyplot as plt

def func(m,n):
    return np.power(m,2) + 8 - np.power(n,3)


fig, ax = plt.subplots()
n = np.linspace(0, 4, 2)
for m in range(0,199):
    ax.plot(n, func(m,n), label=f'm={m}')
plt.ylim(-1, 1)
plt.legend()
plt.grid()
plt.show()