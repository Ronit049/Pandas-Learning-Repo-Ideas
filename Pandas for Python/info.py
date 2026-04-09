# import pandas as pd

# df = pd.read_json("sample_Data.json")

# print("Display the information about the DataSet")
# print(df.info())

import pandas as pd

data = {
    "Name":['Ronit','Atharva','Rohit'],
    "Age":[20,21,19],
    "City":['Bihar','Mumbai','Rajasthan']
}
df = pd.DataFrame(data)

print("Display the information about the DataSet")
print(df.info())
