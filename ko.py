import pandas as pd

#df = pd.read_csv('data.csv')

#op = df.rename(columns={'Salary': "Dollar"} , inplace = True)


#print(df)


      



















people = {
    "first" : ["Ali" , "mohamed" , "omar"],
    "last"  : ["fathy" , "yousef" , 'Ahmed'],
    "email" : ["Alifathy@gmail.com" , "mohamedyousef@gmail.com" , "omarAhmed@gmail.com"]
}

df =pd.DataFrame(people)

collect = df['first'] + "  " + df['last']
df['full_name'] = collect
df.drop(columns = ['first' , 'last'] , inplace = True)
df[['first' , 'last']]  =df['full_name'].str.split(' ' , n =1,expand = True )
new_row = pd.DataFrame([{'first' : 'ziad'}])
df =pd.concat([df , new_row] , ignore_index = True)

#print(df)
         


person = {
        "first" : ["saif" , "nour" ],
        "last"  : ["mj" , "kanda" ],
        "email" : ["saifmj@camare.com" , "nourkanda@car.com" ]
    }
    
    
df2 = pd.DataFrame(person)
compined=pd.concat([ df,df2] , ignore_index = True)
compined = compined.drop(index=5)
print(compined)




