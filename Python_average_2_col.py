import pandas as pd

df = pd.read_csv("C:/Users/felip/Documents/Data_Encoding/Temperatures10.csv")

df["Aver_temp"] = (df["Hi Temp"] + df["Low Temp"]) / 2

max_HiTemp = df["Hi Temp"].max()
min_HiTemp = df["Hi Temp"].min()
max_LowTemp = df["Low Temp"].max()
min_LowTemp = df["Low Temp"].min()

print(f'Max Hi Temp and Min Hi Temp: {max_HiTemp} , {min_HiTemp}')
print(f'Max Low Temp and Min Low Temp: {max_LowTemp} , {min_LowTemp}')

df.to_csv("C:/Users/felip/Documents/Data_Encoding/Temp_Average.csv", index = False)
