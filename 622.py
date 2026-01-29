my_qustion = int(input("enter the number of students detiles you want >>>   "))
def grade(avg):
    if avg >=90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "c"
    elif avg <70 :
        return "FAIL"
student_details = {}
for i in range (1, my_qustion +1):
    name = input ("enter the sudent name >>  ")
    _1st_subject_marks = int(input("enter the 1st subject score >>>   "))
    _2nd_subject_marks = int(input("enter the 2nd subject score >>>   "))
    _3rd_subject_marks = int(input("enter the 3rd subject score >>>   "))

    total = _1st_subject_marks + _2nd_subject_marks + _3rd_subject_marks
    avrage = total // 3
    
    doubt = grade(avrage)
    student_details[name] = {"Grade" : doubt , "avg" : avrage}

student_marks = []
for student,details in student_details.items():
    student_marks.append(details['avg'])

highest_marks = max(student_marks)
# topper = ""

for student , details in student_details.items():
    if details['avg'] == highest_marks:
        topper = student

print(f"the topper is {topper}")
    



