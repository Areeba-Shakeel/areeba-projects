dic = {
    "Table": ["a piece of ferniture","list of facts"],
    "cat": "a small animal"
}

print(dic)


marks ={}

x = input("Enter your Eng Marks: ")
marks.update({"Eng":x})

x = input("Enter your Math Marks: ")
marks.update({"Math":x})        

x = input("Enter your Sci Marks: ")
marks.update({"Sci":x})

print(marks)