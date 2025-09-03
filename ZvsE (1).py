import numpy as np
import numpy.polynomial.polynomial as poly
import matplotlib.pyplot as plt

Z = [18, 36, 54, 86] # atomic number of argon, krypton, xenon, radon
delE = [1.9e-2, 7.5e-3, 4.5e-3, 2.4e-3] #FWHM values

coeffs = poly.polyfit(Z, delE,2)
yfit = poly.polyval(Z, coeffs)

print(coeffs)

plt.figure(dpi=150)
plt.plot(Z, delE, 'b-', marker = 'o', label = 'actual data')
plt.plot(Z, yfit, 'm--', label = 'fitted curve')
plt.title('Atomic no. vs $\Delta E$')
plt.legend()
plt.xlabel('Z')
plt.ylabel('$\Delta E (eV)$')
plt.annotate('Ar', (19, 1.90e-2))
plt.annotate('Kr', (37, 7.50e-3))
plt.annotate('Xe', (55, 4.50e-3))
plt.annotate('Rn', (87, 2.40e-3))
plt.savefig('Z vs delta E.JPEG')

plt.show()

