import csv
import pandas as pd

Temperature = [["Day", "Hi Temp", "Low Temp", "Feel Like", "Rain Rate", "Humidity"],
               ["June 11", 20.3, 13.5, 22, 6.4, 68.7],
               ["June 12", 20, 14.2, 24, 4.4, 71.3],
               ["June 13", 20.2, 13.2, 21, 4.6, 69.7],
               ["June 14", 19.3, 13.2, 23, 3.1, 68.3],
               ["June 15", 20, 13.8, 20, 2, 66.5],
               ["June 16", 20.2, 13.3, 24, 3.6, 68],
               ["June 17", 23.3, 14, 26, 0.5, 60.2],
               ["June 18", 23.2, 14.8, 25, 1.3, 66.3],
               ["June 19", 23.6, 15.4, 26, 1.1, 67],
               ["June 20", 22, 17, 25.5, 3, 68.6]]

with open("C:/Users/felip/Documents/Data_Encoding/Temperatures10.csv", "w", newline = "") as filecsv:
    writer = csv.writer(filecsv)
    writer.writerows(Temperature)

with open("C:/Users/felip/Documents/Data_Encoding/Temperatures10.csv", newline="") as filecsv:
    reader = csv.reader(filecsv)
    for row in reader:
        print(", ".join(row))

infile = "C:/Users/felip/Documents/Data_Encoding/Temperatures10.csv"
df = pd.read_csv(infile)

print(df.to_string(index = False))
