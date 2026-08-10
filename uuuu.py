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




months = ["January", "February" , "march", "April" , "May" , "June" , "July", "August", "September", "October" ,"November" , "December"]

days = [31 , 28 , 31 , 30 , 31 , 30 , 31 , 31 , 30 , 31 , 30 , 31]

monthly_avg =[]
start = 0

for month ,day in zip(months ,days):
    month_sales = sales[start:start + day]
    avg = month_sales.mean()
    monthly_avg.append(avg)
    print(month, "=" , avg)
    start += day


days = np.arange(1, 366)

colors = np.where(sales > sales.mean(), "red", "blue")

fig, axes = plt.subplots(2, 2, figsize=(18, 14))

# Line chart
axes[0, 0].plot(days, sales, "r", label="Daily sales")
axes[0, 0].axhline(sales.mean(), color="blue", linestyle="--", label="Average")
axes[0, 0].set_title("Company Daily Sales")
axes[0, 0].set_xlabel("Days")
axes[0, 0].set_ylabel("Sales")
axes[0, 0].legend()
axes[0, 0].grid(True)

# Histogram
axes[0, 1].hist(sales, bins=10, edgecolor="black")
axes[0, 1].set_title("Distribution of Daily Sales")
axes[0, 1].set_xlabel("Sales")
axes[0, 1].set_ylabel("Frequency")
axes[0, 1].grid(True)

# Scatter plot
axes[1, 0].scatter(days, sales, c=colors, marker='o')
axes[1, 0].set_title("Daily Sales Scatter Plot")
axes[1, 0].set_xlabel("Days")
axes[1, 0].set_ylabel("Sales")
axes[1, 0].grid(True)

# Bar chart
axes[1, 1].bar(months, monthly_avg, color="skyblue", edgecolor="black")
axes[1, 1].set_title("Average Sales per Month")
axes[1, 1].set_xlabel("Months" , labelpad = 35 )
axes[1, 1].set_ylabel("Average Sales")
axes[1, 1].tick_params(axis='x', rotation=45 )

plt.subplots_adjust(hspace = 0.8 , wspace = 0.3 , bottom = 0.2)
plt.show()





