"""
a = int(input("Enter Number1:"))
b = int(input("Enter Number2:"))

#a = int(a)
#b = int(b)


print(f"Sum of {a} and {b} is {a+b}")



sid = input("Enter student id:")

if(sid.isnumeric()):
    sid = int(sid)
else:
    print("Invalid student id or student id should be numeric")
    exit(-1)





sname = input("Enter student name:")
englishmark = int(input("Enter english mark:"))
sciencemark = int(input("Enter science mark:"))
mathsmark = int(input("Enter maths mark:"))
totalmarks = englishmark + sciencemark + mathsmark

print(f"Student Name: {sname}")

"""