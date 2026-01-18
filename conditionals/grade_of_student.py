student_marks = int(input("Enter the valid marks: "))

if (student_marks < 0 or student_marks > 100):
    print(f"{student_marks} is invalid marks")

elif student_marks >= 90:
    print(f"{student_marks} is A Grade")

elif student_marks >= 75:
    print(f"{student_marks} is B Grade")

elif student_marks >= 50:
    print(f"{student_marks} is C Grade")

else:
    print(f"{student_marks} is Fail")
