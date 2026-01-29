student_names = input("enter the names of students present today with commas :  ")

student_list = student_names.title().strip().split(",")
 
if "Abhi" in  student_list:
    print("abhi is present")
else:
    print("abhi is absent")    

student_list.sort() 
print(student_list)  
   







