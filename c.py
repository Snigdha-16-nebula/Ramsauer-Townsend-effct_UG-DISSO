import numpy as np
import matplotlib.pyplot as plt

# Load the data (adjust delimiter if needed)
data = np.loadtxt('output_final_5000_ions_T_Q.txt')

# Split into x and y
x = data[:, 0]
y = data[:, 1]/5000

# Plot
plt.figure(figsize=(12,10))
plt.plot(x, y, marker='o', linestyle='-', color='blue', label='Data')
#plt.text(0.714,0.2284,'[--$\lambda$=0.16658]',color='b')
plt.xlabel('q')
plt.ylabel('Transmission coefficient(T)')
plt.title('Transmission vs q graph')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
