# Problem: 03
# Write a program using a for loop that calculates the sum of even numbers between 1 and 100.
total = 0
for i in range(2,101,2):
    print("The EVEN number is : ", i)
    total += i
print(f"The total of these EVEN numbers is {total}")

