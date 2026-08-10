import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

area = np.array([50 , 60 ,70 , 80 , 90 , 100 ,110 ,120])
price = np.array([500 ,600 ,700 ,820 ,900 ,1020 ,1110 ,1200])




def loss_function(m , b , x ,y):
    total_error = 0
    for i in range(len(x)):
        x_i = x[i]     
        y_i = y[i]
        total_error += (y_i - (m * x_i + b)) ** 2
    return total_error / float(len(x))


def gradient_descent(m_now , b_now ,x ,y ,L):
    m_gradient = 0
    b_gradient = 0

    n= len(x )
    for i in range(n): 
        x_i = x[i]
        y_i = y[i]
        m_gradient += -(2/n) * x_i * (y_i -(m_now * x_i + b_now))
        b_gradient += -(2/n)  * (y_i -(m_now * x_i + b_now))

    m = m_now - m_gradient * L
    b = b_now - b_gradient * L
    return m,b


m = 0
b = 0
L = 0.00001 
epochs = 10000

for i in range(epochs):
    if i % 50 ==0:
        print(f"Epoch: {i}")
    m ,b = gradient_descent(m , b  , area , price ,L)

print(m ,b)
plt.scatter(area , price ,color ="black")
plt.plot(area, [m * x + b for x in area], color="red")
plt.show()

print(m)
print(b)
print(loss_function(m , b ,area ,price ))


#price_input =float(input("Enter price : "))
#Area = (price_input -b) /m
#print("Area = " , Area)

area_input = float(input("Enter Area ="))
price = (area_input * m + b)
print("price = " , price)