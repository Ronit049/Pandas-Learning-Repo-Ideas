import pandas as pd

data = {
    "Name":["Ronit","Keshav","Aaditya","Priyanshu","Aashish","Naman","Rohit","Rakesh","Mohit","Atharva"],
    "Age":[20,20,21,19,22,30,33,40,20,22],
    "Salary":[30000,10000,20000,40000,10000,60000,30000,70000,40000,80000],
    "Performance Score": [88,34,56,56,22,88,86,43,56,86]
}

df = pd.DataFrame(data)

print(df)
print(df.shape)