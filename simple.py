student_name1 =input("enter the student name1:  " ) 
s1_marks =input("enter any 3 marks separated by a space: ")
student_name2 =input("enter the student name2:  " )
s2_marks = input("enter any 3 marks separated by a space: ")

s1_marks_list = s1_marks.split(" ")
s2_marks_list = s2_marks.split(" ")

for ind,num in enumerate(s1_marks_list):
    converted = int(num)
    s1_marks_list.pop(ind)
    s1_marks_list.insert(ind,converted)

for ind,num in enumerate(s2_marks_list):
    converted = int(num)
    s2_marks_list.pop(ind)
    s2_marks_list.insert(ind,converted)

average1 = sum(s1_marks_list) / len(s1_marks_list)
average2 = sum(s2_marks_list) / len(s2_marks_list)


print(f"the avreage of{student_name1} is {average1}")
print(f"the avreage of{student_name2} is {average2}")

