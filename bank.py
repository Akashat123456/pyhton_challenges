name = input("enter the student name >>>  ")
roll_number = int(input("enter the roll number  >>>  "))
_1marks = int(input("enter the 1st subject marks >>   "))
_2marks = int(input("enter the 2nd subject marks >>   "))
_3marks = int(input("enter the 3rd subject marks >>   "))
total_marks = _1marks + _2marks + _3marks
avrage = total_marks/ 3
print(f"student name is {name}")
print(f"roll number = {roll_number}")
print(f"avrage marks = {avrage}")
