import numpy as np
import matplotlib.pyplot as plt

A = 1
B = 0.25
X = []
F = []

n = 10
x = np.linspace(-1,10,10)

y1 = np.zeros(n)
y2 = np.zeros(n)
f = np.zeros(n)

for i in range(n):
    y1[i] = x[i]*x[i] + A*x[i]
    y2[i] = B* np.sin(8.56*np.sqrt(1+x[i])) * np.sin(8.56*np.sqrt(1+x[i]))
    f[i] = y1[i]-y2[i]
    
    #print(x[i], f[i])
    X.append(x[i])
    F.append(f[i])
    
plt.figure(dpi=150)
plt.plot(X, y1, 'r', label = '$ E^2 + AE $')
plt.plot(X, y2, 'b', label = '$ B sin^{2}(1.33 \sqrt{E}) $')
plt.plot(X, F, 'k', label = '$ E^2 + AE - B sin^{2}(1.33 \sqrt{E}) $' )
#plt.legend()
plt.show()
