import random
laptop_guess =random.randint(1 , 101)
attemnts = 0
max_attemnts = 4
while True:
    try:
        attemnts+=1 
        if attemnts == max_attemnts:
            print("you enterd max attempts ")
            break

        user_input = int(input(" guess the number betweern 1  to 100:  "))
        
        if user_input == laptop_guess :
            print(f"your guess is correct it is {user_input}  ")
            break
        elif user_input > laptop_guess:
            print("too high")
        elif user_input < laptop_guess:
            print("too low")
         
    except ValueError as error:
        print("inavlid output please enter a valid number")



print(f"the gussed number is a  {laptop_guess}")
print(f"you tryid to answer in {attemnts} ")

