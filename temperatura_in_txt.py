Temp_Colum_Name = ["Day", "Hi Temp", "Low Temp", "Feel Like", "Rain Rate", "Humidity"]

weather_day_rows = [["June 11", 20.3, 13.5, 22, 6.4, 68.7],
               ["June 12", 20, 14.2, 24, 4.4, 71.3],
               ["June 13", 20.2, 13.2, 21, 4.6, 69.7],
               ["June 14", 19.3, 13.2, 23, 3.1, 68.3],
               ["June 15", 20, 13.8, 20, 2, 66.5],
               ["June 16", 20.2, 13.3, 24, 3.6, 68],
               ["June 17", 23.3, 14, 26, 0.5, 60.2],
               ["June 18", 23.2, 14.8, 25, 1.3, 66.3],
               ["June 19", 23.6, 15.4, 26, 1.1, 67],
               ["June 20", 22, 17, 25.5, 3, 68.6]]

with open("C:/Users/felip/Documents/Data_Encoding/Temperatures10.txt", "w") as file:
    file.write("\t".join(Temp_Colum_Name) + "\n")
    for row in weather_day_rows:
        file.write("\t".join(map(str, row)) + "\n")

with open("C:/Users/felip/Documents/Data_Encoding/Temperatures10.txt", "r") as file:
    file_view = file.read()
    
print(file_view)

Temp_Colum_Name.append("Avg Temp")
for row in weather_day_rows:
    avg_temp = (row[1] + row[2]) / 2
    row.append(avg_temp)

with open("C:/Users/felip/Documents/Data_Encoding/Temperatures10_Avg.txt", "w") as file:
    file.write("\t".join(Temp_Colum_Name) + "\n")
    for row in weather_day_rows:
        file.write("\t".join(map(str, row)) + "\n")

with open("C:/Users/felip/Documents/Data_Encoding/Temperatures10_Avg.txt", "r") as file:
    file_view2 = file.read()
    
print(file_view2)

hi_temp = [row[1] for row in weather_day_rows]
low_temp = [row[2] for row in weather_day_rows]

min_hi_temp = min(hi_temp)
max_hi_temp = max(hi_temp)
min_low_temp = min(low_temp)
max_low_temp = max(low_temp)

print(f'Max Hi Temp and Min Hi Temp: {max_hi_temp} , {min_hi_temp}')
print(f'Max Low Temp and Min Low Temp: {max_low_temp} , {min_low_temp}')