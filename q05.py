#. Grade report from a dictionary
students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}
total = 0
for name,marks in students.items():
    if marks>=80:
      grade=  " A"
    elif marks>=79:
     grade =" B"
    elif marks>=69:
     grade=" C"
    else:
        print("F")
    print(name,grade)
    total = total + marks
    average = total / len(students)
    print("Average:", average)