import csv
with open(r"C:\\Users\\shety\\Data Handling\\industry.csv",newline='') as csvfile:
    data=csv.reader(csvfile,delimiter='\t')
    for row in data:
        print(''.join(row))
