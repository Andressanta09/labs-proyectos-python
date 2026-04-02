import pandas as pd

df1 = pd.read_csv('TemperaturesLab4_101.csv')
df2 = pd.read_csv('TemperaturesLab4_202.csv')
df3 = pd.read_csv('TemperaturesLab4_303.csv')

df_combinado = pd.concat([df1, df2, df3])

df_combinado.to_csv('Temp_comb_citys011.csv', index=False)

df = pd.read_csv('Temp_comb_citys011.csv')

df_max_temp = df.groupby('City')['Temperature'].max().reset_index()

df_max_temp.to_csv('max_temp_by_city.csv', index=False)

df_combinado.head()
df_combinado.info

df_max_temp.head(10)