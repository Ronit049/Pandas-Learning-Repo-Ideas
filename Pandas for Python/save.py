import pandas as pd

data = {
    "Name":['Ronit','Atharva','Rohit'],
    "Age":[20,21,19],
    "City":['Bihar','Mumbai','Rajasthan']
}
df = pd.DataFrame(data)
print(df)


# df.to_csv("output.csv")
# df.to_excel("output.xlsx", index= False)
df.to_json("output.json")