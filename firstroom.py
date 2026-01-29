user_input = input("enter the word :  ")
new_input = user_input.replace(" " , "")
vowels = ["a", "e","i","o","u"]
vowel_count = 0
con_count = 0 
for char in new_input:
    if char in vowels:
        vowel_count+= 1
    else:
        con_count+=1 

print(vowel_count)
print(con_count)