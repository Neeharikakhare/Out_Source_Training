students_marks = { 
    "Rahul" : 85,
    "Priya" : 90,
    "Rohan" : 65
    }
for student, marks in students_marks.items():
    if marks > 75:
        print("Pass")

    else:
        print("Fail")