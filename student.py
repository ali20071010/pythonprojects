import matplotlib.pyplot as plt
import numpy as np

hours = np.array([1 ,2 ,3 ,4 ,5 ,6 ,7 ,8 ,9 ,10 ,11 ,12])
grades = np.array([60 ,65 ,70 ,75 ,80 ,85 ,90 ,91 ,93 ,95 ,97,99])

def loss_function(m , b , x  , y):
    total_error =0
    for i in range(len(x)):
        k =x[i]
        h =y[i]
        total_error += (h - (m * k + b)) **2
    return total_error / float(len(x))    

    
def gradient_descent(m_now , b_now , x , y , L):
    m_gradient =0
    b_gradient =0
    n =len(x)
    for i in range(n):
        k =x[i]
        h =y[i]
        m_gradient += -(2/n) * k * (h - (m_now*k +b_now))
        b_gradient += -(2/n)  * (h - (m_now*k +b_now))
    m = m_now - m_gradient * L
    b = b_now - b_gradient * L

    return m ,b



m =0
b =0
L =0.001
epochs =10000
for i in range(epochs):
    if i % 100 ==0 :
        print("Epochs =" , i)
    m ,b = gradient_descent(m , b , hours ,grades , L)

print(m ,b)
plt.scatter(hours , grades , color ="blue")
plt.plot(hours ,[m *x  +b for x in hours], color = "black")
plt.title(" Realtion between Hours and Degres ")
plt.xlabel("Study hours")
plt.ylabel("Grades")
plt.grid(True)
plt.show()


hours_input = float(input(" Enter hours = "))
grades = (hours_input * m +b ) 
print("Grades = " , grades)

grades_input = float(input("Enter grades = "))
hours = (grades_input - b) / m
print("Hours = " , hours)