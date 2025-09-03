import numpy as np
import numpy.polynomial.polynomial as poly
import matplotlib.pyplot as plt

Z = [10,18, 36, 54, 86] # atomic number of neon,argon, krypton, xenon, radon
V=[7.21,19.62,43.51,70.81,115.06]
coeffs = poly.polyfit(Z, V,1)
yfit = poly.polyval(Z, coeffs)
plt.plot(Z, V, 'ro', marker = 'o', label = 'actual data')
plt.plot(Z, yfit, 'b--', label = 'fitted curve')
plt.title('Atomic no. vs V')
plt.legend()
print(coeffs)
plt.show()


