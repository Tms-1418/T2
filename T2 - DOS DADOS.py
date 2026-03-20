import numpy as np
import matplotlib.pyplot as plt

# valores
x = np.arange(2,13)
p = np.array([1,2,3,4,5,6,5,4,3,2,1])/36

# PMF
plt.stem(x, p)
plt.title("Probabilidad - Suma de dos dados")
plt.xlabel("x")
plt.ylabel("P(X=x)")
plt.show()

# CDF
cdf = np.cumsum(p)

plt.step(x, cdf, where='post')
plt.title("Acumulativa - Dos dados")
plt.xlabel("x")
plt.ylabel("F(x)")
plt.show()