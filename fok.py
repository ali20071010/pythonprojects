import matplotlib.pyplot as plt


compaines = ["Company A" , "Company B" , "Company C" , "Company D"]
revenue = [200000 , 100000 , 300000 , 400000]
revenue2 = [300000 , 200000 , 200000 , 500000]
index = list(range(len(revenue)))
bar_width = 0.25

plt.bar([ind - bar_width for ind in index] , revenue , width = bar_width , label = "in 2020")
plt.bar(index , revenue2 , width = bar_width , label = "in 2021")
plt.legend(loc ="best")
plt.title("Revenue ($) for compaines ")
plt.xticks([ind - bar_width  / 2  for ind in index]  , compaines)
plt.xlabel("Company names")
plt.ylabel("Revenue ($)")
plt.grid(True)
plt.show()
 



