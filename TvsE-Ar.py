


import numpy as np
import matplotlib.pyplot as plt
from math import *

a = 18.68 # atomic radius in Rydberg unit
v1 =70.81 # V0 in Rydberg unit

En = np.linspace(1,100, 10000) #energy range
k=np.sqrt(En)

def T(E):
    return 1/ (1 + ((v1**2*(np.sin(k*a)**2)) / 4*E*(v1+E)))
    
plt.figure(dpi=150)
plt.title('Transmission Coeffcient vs Width of Potential Well (Ar)')
plt.plot(En, T(En), 'r')

plt.xlabel('E')
plt.ylabel('T')
plt.xlim(1.1,2.5)
plt.savefig('T vs E-Ar.PDF')
#plt.axhline(0.5)
plt.grid()
plt.show()




