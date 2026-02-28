name = (input("Entre your name: "))
print(len(name))


number = int(input("Enter your number: "))

if(number %2 == 0):
    print("Number", "is Even number")

else:
    print("Number", "is Odd number")



a = int(input("Enter your number: "))
b = int(input("Enter your number: "))   
c = int(input("Enter your number: "))

if (a>b) and (a>c):
    print("A is greater")
elif (b>a) and (b>c):
    print("B is greater")
else:
    print("C is greater")