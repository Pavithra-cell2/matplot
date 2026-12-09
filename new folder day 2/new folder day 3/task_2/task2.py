import pandas as pd
from pathlib import Path

df= pd.read_csv(Path(__file__). parent/ "employees.csv")
print("csv file loaded successfully")
print(df)

#requirement 2
#display first 5 rows
print("\nfirst 5 rows:")
print(df.head())
#display dataframe information
print("\nstatistical description:")
df.info()
#display statistical description
print("\nstatistical description:")
print(df.describe())

#requirement 3

print("\nname column:")
print(df["name"])

print("\nname and salary:")
print(df[["name", "salary"]])

#requirement 4
#loc[]:
print("\nchennai employees:")
print(df[["name","city"]])
chennai = df[df["city"].astype(str).str.strip().str.lower()=="chennai"]
print(chennai["name"])

#iloc[]:

print("\ndata slice:")
print(df.iloc[0:3,1:3])

#requirement 5
#  #salary above 50000
 
high_salary = df[df["salary"] > 50000] 
print("\nsalary above 50000:") 
print(len(high_salary), "employees")

 #it department employees
  
it_employees = df[df["department"].astype(str).str.strip().str.lower() == "it"] 
print("\nit department:") 
print(it_employees["name"])


