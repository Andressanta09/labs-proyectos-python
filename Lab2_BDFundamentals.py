import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

Positive_delay_csv = "C:/Users/felip/Documents/BigData_Fundamentals/lab_w5/description_delay_positive_only.csv"
df = pd.read_csv(Positive_delay_csv)

print(df.head())
