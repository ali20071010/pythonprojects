import pandas as pd

df = pd.read_csv(('data.csv'))


#print(df['Salary'].median())

#print(df['Salary'].count())

#print(df['Love'].value_counts())




country_grp = df.groupby(['country'])

print(country_grp['Programming'].apply(lambda x : x.str.contains('python').sum().counts(normalize = True)))   

#filt = df['country'] == 'egypt'
#print(df.loc[filt]['Salary'].value_counts()) 


#print(df.median(numeric_only = True))


























#person = {
#    'first' : ["Ali" , "mohamed" , "Ahmed"],
#    'last'  : ["Fathy" , "Alashram" , "omar"],
#    'email' : ["AliFathy@gmail.com" , "mohamedAlashram@gmail.com" , "Ahmedomar@gmail.com"]

#}


#df = pd.DataFrame(person)

#df.sort_values(by = 'last' , ascending = False , inplace = True)
#df.sort_values(by = 'last' ,  inplace = True)
#df.sort_values(by = ['last' , 'first']   , ascending = False , inplace = True)
        
 
#print(df)








