# Here we are doing data manipulation 
import pandas as pd
# # this is for print data in csv formate 
# # read data from CSV file into a dataframe
# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# '''
# here we can also use "utf-8" but it is not working here so i use "utf"
# "utf" and "latin" are two common encoding standard

# '''
#---------------------------------------------------------------------------
# # this for read data in excel 
# df = pd.read_excel("SampleSuperstore.xlsx")
#---------------------------------------------------------------------------
df = pd.read_json("sample_Data.json")
print(df)