# Movies = []
# mov1 = input("Enter the name of the movie: ")
# mov2 = input("Enter the name of the movie: ")
# mov3 = input("Enter the name of the movie: ")
# Movies.append(mov1)
# Movies.append(mov2)
# Movies.append(mov3)
# print(Movies)


list = [1,2,3,4,5]

copy_list = list.copy()
copy_list.reverse()

if list == copy_list:
    print("List is Palindrome")
else:
    print("List is not Palindrome")