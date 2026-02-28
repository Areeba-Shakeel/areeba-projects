# cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
# heros = ["batman", "superman", "spiderman", "ironman", "wonderwoman"]


# def print_len(list):
#     print("The length of the list is: ", len(list))


# def print_list(list):
#     for item in list:
#         print(item, end= " ")

# print_list(cities)


# Factorial function


def factorial(f):
    fact = 1
    for i in range(1, f+1):
       fact *= i
    print(fact)

factorial(int(input("Enter a number to find its factorial: ")))