import numpy as np
import matplotlib.pyplot as plt

x = np.arange(1,7)
p = np.ones(6)/6

# PMF
plt.stem(x, p)
plt.title("Función de Probabilidad - Dado")
plt.xlabel("x")
plt.ylabel("P(X=x)")
plt.show()

# CDF
cdf = np.cumsum(p)

plt.step(x, cdf, where='post')
plt.title("Función Acumulativa - Dado")
plt.xlabel("x")
plt.ylabel("F(x)")
plt.show()