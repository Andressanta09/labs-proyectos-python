import csv
import pandas as pd

# Configuración para mostrar todas las columnas
pd.set_option('display.max_columns', None)

infile = "C:/Users/felip/Downloads/power-laws-forecasting-energy-consumption-weather.csv" #demaciado largo
#infile = "C:/Users/felip/Downloads/power-laws-forecasting-energy-consumption-metadata.csv"
df = pd.read_csv(infile)

print(df.head(10))
#print(df.to_string(index = False))
