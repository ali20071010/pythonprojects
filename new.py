data = [12 ,15 , 18 , 20 , 22 , 25 , 28 ,30]
total = 0

for x in data:
    total += x 

Mean = total / len(data)   


Variance = 0

for y in data:

    Variance += (Mean - y)**2

Variance = Variance / len(data)

Std = Variance ** 0.5
print(f"Mean = {Mean}")
print(f"Variance = {Variance}")
print(f"STD = {Std}")   

     



