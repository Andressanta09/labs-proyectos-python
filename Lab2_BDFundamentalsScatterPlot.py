import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

Delay_csv = "C:/Users/felip/Documents/BigData_Fundamentals/lab_w5/Delay_Count1.csv"
df = pd.read_csv(Delay_csv)

print(df.head())

plt.figure(figsize=(10, 6))

sns.scatterplot(x = 'DepDelay', y = 'ArrDelay', hue = 'Description', data = df, color = 'yellow')

plt.title('Delay')
plt.xlabel('ArrDelay')
plt.ylabel('DepDelay')
plt.legend(loc='lower right')
plt.grid(True, linestyle = '--')
plt.savefig("C:/Users/felip/Documents/BigData_Fundamentals/lab_w5/Delay_Count1.png")
plt.show()