import csv
# open the file in read mode
# encoding="utf8" ensures that the file is read using UTF-8 encoding, which supports a wider range of characters.
with open('country.csv', encoding="utf8") as f:      # don't forget to update the file path as per your system
# create the csv reader object and delimiter is comma
    csv_reader = csv.reader(f, delimiter = ',')
    # loop through the file object and read the content
    for line in csv_reader:
        print(line)

        import csv

with open('country.csv') as csv_file:
    reader = csv.reader(csv_file, delimiter=';', quotechar='!')
    for row in reader:
        print(row)

        import csv

with open('country.csv', encoding="utf8") as f:
    csv_reader = csv.reader(f)
    for line_no, line in enumerate(csv_reader, 1):
      # This following line checks if the current row is the first row (header row).
        if line_no == 1:
            print('Header:')
            print(line)  # header
            print('Data:')
        else:
            print(line)  # data

        import csv

with open('country.csv', encoding="utf8") as f:
    csv_reader = csv.reader(f)

    # skip the first row
    next(csv_reader)

    # show the data
    for line in csv_reader:
        print(line)    


        import csv

with open('country.csv', encoding="utf8") as f:
    csv_reader = csv.DictReader(f)
    # skip the header
    next(csv_reader)
    # show the data
    for line in csv_reader:
        print(f"The area of {line['name']} is {line['area']} km2")
        # above line is same as below line
        #print("The area of " + line['name'] + " is " + line['area'] + " km2")

        import csv

fieldnames = ['country_name', 'area', 'code2', 'code3']

with open('country.csv', encoding="utf8") as f:
    csv_reader = csv.DictReader(f, fieldnames)
    next(csv_reader)
    for line in csv_reader:
        print(f"The area of {line['country_name']} is {line['area']} km2")