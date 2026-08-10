import math

x =[ 2 , 4 , 6 , 8 ]
y =[ 3 , 5 , 7 , 9 ]


mean_x = sum(x)/len(x)
mean_y = sum(y)/len(y)

numerator = 0
mean_x_square = 0
mean_y_square = 0

for i in range(len(y)):
    dx = x[i] - mean_x
    dy = y[i] - mean_y
    numerator += dx * dy
    mean_x_square += dx * dx
    mean_y_square += dy * dy

correlation = numerator / math.sqrt(mean_x_square * mean_y_square)
print(f"Correlation = {correlation}")


       