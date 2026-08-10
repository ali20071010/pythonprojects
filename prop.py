cars = 450
Buses = 250
Bikes = 150
Trucks = 100
Motorcycle = 50

total = cars + Buses + Bikes + Trucks + Motorcycle 


Transport_probability = {
    "cars" : ((cars / total)* 100),
    "Buses" : ((Buses / total)*100),
    "Bikes" : ((Bikes / total)*100),
    "Trucks" : ((Trucks / total)*100),
    "Moto" : ((Motorcycle / total)*100)


}

for transport , percentage in Transport_probability.items():
    print(f"Choose : {transport} = {percentage:.2f}% ")



Transport_complement = {
    "cars" : 100-((cars / total)* 100),
    "Buses" : 100-((Buses / total)*100),
    "Bikes" : 100-((Bikes / total)*100),
    "Trucks" : 100-((Trucks / total)*100),
    "Moto" : 100-((Motorcycle / total)*100)

}
    
for transport , percentage in Transport_complement.items():
    print(f"Not_Choose : {transport} = {percentage:.2f}% ")



for key , p in Transport_probability.items():
    m = Transport_complement[key]
    #if round( p + m , 2) ==100:
    if p + m == 100:
        print("Valid")
    else:
        print("Invalid")    



