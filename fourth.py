user_input1 = int(input("enter the first value >>  "))
user_input2 = int(input("enter the second value >>  "))
if user_input1 >10 and user_input2 >10:
    print ("both numbers are greater than 10 ")
elif user_input1 <5 or user_input2<5:
    print(" one value is less than 5 ")
elif user_input1< user_input2:
    print(" first value is less than second value ")
