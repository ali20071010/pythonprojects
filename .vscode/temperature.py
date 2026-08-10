import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Egypt_Weather_2000_2025.csv")

A = df["Month"].min()
B = df["Month"].max()

C = df["Year"].min()
D = df["Year"].max()

E = df["Temperature"].min()
F = df["Temperature"].max() 

G = df["Rainfall"].min()
H = df["Rainfall"].max()

I = df["Humidity"].min()
J = df["Humidity"].max() 

df["Average Temperature"] = df.groupby("Governorate")["Temperature"].transform("mean")

df["Average Rainfall"] = df.groupby("Governorate")["Rainfall"].transform("mean")

df["Average Humidity"] = df.groupby("Governorate")["Humidity"].transform("mean")

with open("output.md", "w", encoding="utf-8") as f:
    f.write(df.to_markdown(index=False))  



yearly_avg = df.groupby(["Governorate", "Year"])[["Temperature", "Rainfall", "Humidity"]].mean().reset_index()
with open("yearly_averages.md", "w", encoding="utf-8") as f:
    f.write(yearly_avg.to_markdown(index=False))


# Highest and lowest temperature

governorate_avg_temp = df.groupby("Governorate")["Temperature"].mean()
print("The governorate with the higest temperature = ", governorate_avg_temp.idxmax() , "=" , governorate_avg_temp.max())  
print("The governorate with the lowest temperature = ", governorate_avg_temp.idxmin() , "=" , governorate_avg_temp.min())  
print("*****************************************************************************************************************")

# Highest and lowest Rainfall

governorate_avg_rain = df.groupby("Governorate")["Rainfall"].mean()
print("The governorate with the higest rainfall = ", governorate_avg_rain.idxmax() , "=" , governorate_avg_rain.max())  
print("The governorate with the lowest rainfall = ", governorate_avg_rain.idxmin() , "=" , governorate_avg_rain.min())  
print("*****************************************************************************************************************")

# Highest and lowest Humidity

governorate_avg_humidity = df.groupby("Governorate")["Humidity"].mean()
print("The governorate with the higest humidity = ", governorate_avg_humidity.idxmax() , "=" , governorate_avg_humidity.max())
print("The governorate with the lowest humidity = ", governorate_avg_humidity.idxmin() , "=" , governorate_avg_humidity.min())



temp_sorted = governorate_avg_temp.sort_values(ascending = False) 
rain_sorted = governorate_avg_rain.sort_values(ascending = False)   
humidity_sorted = governorate_avg_humidity.sort_values(ascending = False)   


combined_ranking = pd.concat(
    [temp_sorted.reset_index(), rain_sorted.reset_index(), humidity_sorted.reset_index()],
    axis=1
)

with open("governorate_ranking.md", "w", encoding="utf-8") as f:
    f.write(combined_ranking.to_markdown(index=False))
                                                                              


year_egypt_avg= df.groupby("Year")[["Temperature" , "Rainfall" , "Humidity"]].mean()
print(year_egypt_avg.to_markdown(index = True))


temp_corelation = df["Year"].corr(df["Temperature"])
rain_corelation = df["Year"].corr(df["Rainfall"])
humidity_corelation = df["Year"].corr(df["Humidity"])
print(temp_corelation)
print(rain_corelation)
print(humidity_corelation)


   

#bar Temperature

#governorate_names = governorate_avg_temp.index
#temperature_values = governorate_avg_temp.values
#plt.bar(governorate_names , temperature_values)
#plt.title("Average Temperature per Governorate")
#plt.ylabel("Temperature (C)")
#plt.xticks(rotation = 90)
#plt.show()

#bar rain

#governorate_Rain = governorate_avg_rain.index
#rain_values = governorate_avg_rain.values
#plt.bar(governorate_Rain  , rain_values )
#plt.title("Average Rainfall per Governorate")
#plt.ylabel("Rain (mm)")
#plt.xticks(rotation = 90)
#plt.show()




#bar humidity

#governorate_Humidity = governorate_avg_humidity.index
#humidity_values = governorate_avg_humidity.values
#plt.bar(governorate_Humidity  , humidity_values )
#plt.title("Average Humidity per Governorate")
#plt.ylabel("Humidity (%)")
#plt.xticks(rotation = 90)
#plt.show()


#line temperature
 
#Temp_index = year_egypt_avg["Temperature"].index
#Temp_values = year_egypt_avg["Temperature"].values
#plt.plot(Temp_index , Temp_values)
#plt.title("Temperature Trend in Egypt (2000 - 2025 )")
#plt.ylabel("Temperature (C)")
#plt.xticks(list(range(2000 , 2026 , 1)) , rotation = 90)
#plt.show()





#line rain

#rain_index = year_egypt_avg["Rainfall"].index
#rain_values = year_egypt_avg["Rainfall"].values
#plt.plot(rain_index , rain_values)
#plt.title("Rainfall Trend in Egypt (2000 - 2025 )")
#plt.ylabel("Rain (mm)")
#plt.xticks(list(range(2000 , 2026 , 1)) , rotation = 90)
#plt.show()



# line humidity

Humidity_index = year_egypt_avg["Humidity"].index
Humidity_values = year_egypt_avg["Humidity"].values
plt.plot(Humidity_index , Humidity_values)
plt.title("Humidity Trend in Egypt (2000 - 2025 )")
plt.ylabel("Humidity (%)")
plt.xticks(list(range(2000 , 2026 , 1)) , rotation = 90)
plt.show()




correlation_matrix = df[["Temperature", "Rainfall", "Humidity"]].corr()
sns.heatmap(correlation_matrix, annot=True)
plt.title("Correlation between Temperature, Rainfall, and Humidity")
plt.show()