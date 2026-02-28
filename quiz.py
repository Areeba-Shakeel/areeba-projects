# for i in range(1, 11):
#     for q in range(1, 11):
#         print(f"{i} x {q} = {i*q}")
#     print()

# a = int(input("Enter a number: "))

# for t in range(1, a+1):
#     for j in range(1, 11):
#         print(f"{t} x {j} = {t*j}")
#     print()

# User se input
# X = float(input("Enter the base (X): "))
# Y = int(input("Enter the exponent (Y): "))

# result = 1  # Start with 1

# for i in range(Y):
#     result *= X  # Multiply X, Y times

# print(f"{X} raised to the power {Y} is {result}")
# List of numbers
numbers = [12, 45, 23, 67, 89, 34, 22]

largest = numbers[0]

i = 1

while i < len(numbers):
    if numbers[i] > largest:
        largest = numbers[i]  
    i += 1 

print("The largest number is:", largest)
