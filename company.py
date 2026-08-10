import numpy as np 

Apple = 320
Orange = 210
Banana = 170
Mango = 150
Grape = 90
Peach = 60

total = Apple + Orange + Banana + Mango + Grape + Peach

if total / 1000 ==1:
    print("Probability")
else:
    print("No Probability")    


Fruits = {
    "Apple" : ((Apple  / total)*  100),
    "Orange": ((Orange / total)*  100),
    "Banana": ((Banana / total)*  100),
    "Mango" : ((Mango  / total)*  100),
    "Grape" : ((Grape  / total)*  100),
    "Peach" : ((Peach  / total)*  100),
}


for fruits , percentage in Fruits.items():
    print(f"Choose:{fruits} = {percentage}%")


Max = max(Fruits , key = Fruits.get)
Min = min(Fruits , key = Fruits.get)
Max_number = max(Fruits.values())
Min_number = min(Fruits.values())
print("Highist Probability = " , Max )
print("lowest Probability = " , Min )
print("Highist_Probability_number = " , Max_number )
print("lowest_Probability_number = " , Min_number )

print(sorted(Fruits , key = Fruits.get))
print(sorted(Fruits , key = Fruits.get , reverse =True))
