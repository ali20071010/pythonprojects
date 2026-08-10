import matplotlib.pyplot as plt
import numpy as np



sales = np.random.randint(500 , 2000 , 365)

print(" Total Sales = " , sales.sum())

print(" Avrage Sales = ", sales.mean())

print(" Max Sales = ", sales.max())

print(" Min Sales = ", sales.min())

print(" Standard Deviation = ", sales.std())

above_avg_days = np.sum(sales > sales.mean())
print("Days above average = " , above_avg_days) 

below_days = np.sum(sales < 1000)
print( "Days below = " , below_days)

print("Top 10 days sales = " , sales[:10])
 
top_ten_days = np.sort(sales)[-10:][::-1]
print("Top Ten Days Sales = " , top_ten_days) 




months = ["January", "February" , "march", "April" , "May" , "June" ,"July", "August", "September", "October" ,"November" , "December"]

days = [31 , 28 , 31 , 30 , 31 , 30 , 31 , 31 , 30 , 31 , 30 , 31]

monthly_avg =[]
start = 0

for month ,day in zip(months ,days):
    month_sales = sales[start:start + day]
    avg = month_sales.mean()
    monthly_avg.append(avg)
    print(month, "=" , avg)
    start += day


# line chart

days = np.arange(1 ,366)
plt.plot(days , sales , "r" , label = "Dayily sales")
plt.title(" company Daily Sales ")
plt.legend()
plt.xlabel("Days")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

#Histogram

plt.hist(sales , bins = 10 , edgecolor = "black")
plt.title("Distribution of Daily Sales ")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()


# Scatter Plot

colors = np.where(sales > sales.mean() ,"red" , "blue")
plt.figure(figsize=(10 , 5))
plt.xlabel("Days")
plt.ylabel("Sales")
plt.scatter(days , sales , c = colors , marker = 'o')
plt.grid(True)
plt.title(" Daily Sales Scatter Plot ")
plt.show()

# Bar chart

plt.figure(figsize=(14 , 7))
plt.bar(months , monthly_avg , color = "skyblue" , edgecolor = "black")
plt.title("Average Sales per Month ")
plt.xlabel(" Months ")
plt.ylabel(" Average Sales ")
plt.show()




