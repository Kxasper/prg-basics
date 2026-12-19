import csv

with open("08-FileHandling/it_company.csv", "r") as f:
    reader=csv.reader(f)
    for x in reader:
        if x[2]=='Software Engineer':
            print(x[0], x[1],"-", x[2])

