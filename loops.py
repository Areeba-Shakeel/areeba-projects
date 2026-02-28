i = 100
while i >= 1:
    print(i)
    i -= 1  

i = 1 
n = int(input("Enter a number: "))
while i <= 10:
    print(n * i )
    i += 1


list = ["afan", "sahiba", "sahil", "rumaisa", "anas", "adil", "zara", "soniya", "sohaib", "saima"]
index = 0
while index < len(list):
    print(list[index])
    index += 1


n = 5 

sum = 0 

for i in range(1, n+1):
    sum = sum + i       
print("The sum is: ", sum)