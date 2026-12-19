"""

    if (condition):
        Condition 01 true value
    elif (condition2):
        Condition 02 true value
    elif (condition3):
        Condition 03 True Value
    else: 
        Condition 


    Question 6 - Student Grade Calculation
    Write a Python program to input a student 's examination marks and display the relevant grade.

    Marks    Grade
    75
    65
    55


"""



mark = int(input("Enter the student marks: "))
grade = ""

if (mark >= 75):
    grade = "A"
elif (mark >= 65):
    grade = "B"
elif (mark >= 55):
    grade = "C"
elif (mark >= 35):
    grade = "S"
else:
    grade = "F"

print("Grade is ", grade)



