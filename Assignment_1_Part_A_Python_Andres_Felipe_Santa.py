#The following code is for when a txt file is provided, the lines with 3 # symbols are the executable, those with 1 # are an explanation
#The path of the file.txt
###path_file = '/user/felip/file.txt'

#Open and read the file
###with open(path_file, 'r') as file:
    #Read the content of the file.
    ###content = file.read()
    #Split content according to commas
    ###data = content.split(',')

# Print the list according to the file
###print(data)

data = [3.5, 6.2, 8.1, 12.3, 7.0, 5.8, 9.2, 12.4] #Data for example
data.sort() #Sort the data from smallest to largest.
print(data)
n = len(data) #Counts the amount of data.

#Calculate the mean.
mean = float(sum(data)/(n))
print(f'Mean: {mean:.4f}') #Prints the mean with 4 decimal places.

#Calculate the Variance.
Deviation = 0
for i in data:
    Deviation += (i - mean) ** 2 #Calculate the square of the deviations from the mean.
variance = Deviation/(n-1)
print(f'Variance: {variance:.4f}') #Prints the variance with 4 decimal places.

#Calculate the Standard Deviation.
Standard_dev = variance**(1/2)
print(f'Standard Deviation: {Standard_dev:.4f}') #Prints the standard deviation with 4 decimal places.

#Show the minimum value.
Minimum = data[0]
print('Minumun:', Minimum)

#Show the maximum value.
Maximum = data[(n-1)]
print('Maximum:', Maximum)

#Calculate the Median.
if n % 2 == 1: #If the total data is odd.
    x = ((n + 1) // 2) - 1
    median = data[x]
    print(f'Median: {median:.2f}' )
else: #If the total data is even.
    x = n//2
    a = x - 1
    median = float((data[a] + data[x])/2)
    print(f'Median: {median:.2f}')