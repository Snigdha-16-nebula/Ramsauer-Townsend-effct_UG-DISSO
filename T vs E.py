import numpy as np
import matplotlib.pyplot as plt
from math import *
V0=19.62
a=1.88
E=np.linspace(0.001,100,100)
def T(E):
    return 1/((V0*V0*(np.sin(a*np.sqrt(E)))**2)/(4*E*(E+V0)))
plt.plot(E,T(E))
plt.xlabel('E')
plt.ylabel('T')
plt.xlim(0,2)
plt.show()
                
    
