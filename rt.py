import numpy as np
import matplotlib.pyplot as plt
V_0=23.48
alpha=5.36
En=np.linspace(0.1,10,100)
e=En/V_0
def Tn(e):
    return 1/(1+((np.sin(alpha*(np.sqrt(1+e))**2))/(4*e*(e+1))))
plt.plot(e,Tn(e))
plt.xlabel('e')
plt.ylabel('T')    
plt.show()
