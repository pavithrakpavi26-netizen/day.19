import csv

rows = [
    ["Name", "Grade", "Status"],
    ["Alice", "A", "Pass"],
    ["Bob", "B", "Pass"],
    ["Charlie", "F", "Fail"]
]

with open("student.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

import csv

with open("student.csv", "r") as file:
    reader = csv.DictReader(file)   # reads rows as dictionaries

    print("Student who Passed:\n")

    for row in reader:
        if row["Status"] == "Pass":
            print(row["Name"])
