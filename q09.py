#  Student report card
students = [
    {"name": "Ali", "marks": [80, 75, 90]},
    {"name": "Sara", "marks": [95, 88, 92]},
    {"name": "Ahmed", "marks": [55, 62, 48]}
]
topper = ""
highest_average = 0

for student in students:

    name = student["name"]
    marks = student["marks"]

    total = 0

    for mark in marks:
        total = total + mark

    average = total / len(marks)

    if average >= 60:
        print(name, round(average, 2), "Pass")
    else:
        print(name, round(average, 2), "Fail")

    if average > highest_average:
        highest_average = average
        topper = name

print("Topper:", topper)
