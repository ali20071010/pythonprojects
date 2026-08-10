import matplotlib.pyplot as plt
import numpy as np

A = np.random.randn(150 ,2)
A[:50] += 4
A[50:100] -= 4
A[100:]

Y = np.zeros(150)
Y[:50] = 0
Y[50:100] = 1 
Y[100:] = 2

plt.scatter(A[:,0],A[:,1] , c = Y , s = 200 , maker = '*' ,alpha = 0.6)

plt.title(" My Data ")

plt.xlabel(" Feature 1 ")
plt.ylabel(" Feature 2 ")

plt.grid(True)
plt.show()

