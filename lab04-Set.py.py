"""
a = {10,20,30,60,89,20,10}

print(a)

lst = [10,20,30,60,89,20,10,10]
print(set(lst))
"""

a = {1.0, "Hello", (1, 2, 3)}

a.add(2)
lst = [10,20,30,60,89,20,10]
print(lst)
print(type(lst))
print(list(set(lst)))
tup = (10,20,30,60,89,20,10)
print(tup)
print(type(tup))

a = [] 

a = [10,20,30]
print(a)
print(type(a))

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
    