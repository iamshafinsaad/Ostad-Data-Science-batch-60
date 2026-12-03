# Problem: 01 
# Write a Python program that takes a number as input and checks whether it is even or odd.
a = int(input("Enter the number u wanna check :  "))
print()
if a < 0:
    print("Please enter a positive integer.") 
elif a >= 0 and a%2 == 0:
    print("Your enter number is \033[92m EVEN.\033[0m")
else: 
    print("Your enter number is \033[94m ODD.\033[0m")
