import csv

def csvReader(file):
    trails = []

    with open(file, "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            for key in row:
                try:
                    row[key] = float(row[key])
                except ValueError:
                    pass
            trails.append(row)
    print("Read CSV File")
    return trails