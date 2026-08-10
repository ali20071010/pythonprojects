import pandas as pd

df = pd.read_csv('ppl.csv')




#print(df["Salary"].dtype)

#df["Salary"] = df['Salary'].astype(float)
#print(df['Salary'].dtype)
#print(df)

#df["Job_Avg_Salary"] = df.groupby("Job")["Salary"].transform("mean")
#df.groupby("Job").filter(lambda x : x["Salary"].mean() > 2500 )
#print(df['Data'])

df['Date'] = pd.to_datetime(df['Date'])
print(df)


#df.loc[0  , "Salary"] = None
#df["Salary"] = df["Salary"].fillna(4000)
#print(df.to_markdown(index = True))

#df.loc[1 : 3 , "Salary"] = None
#df["Salary"] = df["Salary"].bfill()                                                                     
#print(df.to_markdown(index = True))

#df.loc[0 : 3 , "Salary"] = None
#print(df.isna().mean() *100)
#df["Salary"] = df.groupby("Job")["Salary"].transform(lambda x : x.fillna(x.mean()))
#print(df.to_markdown(index = True))
           
#print(df.dtypes)
#df.iloc[0 : 4 , 3] = None




#print(df.isna())
#print(df.isna().sum())
     



#print(df.to_markdown(index = False))

