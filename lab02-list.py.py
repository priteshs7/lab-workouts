""""
a = 10
b = 20
c = 25

n = [10,20,25]

print(type(n))
""

n = ["Spark",100,12.5,True]
print(n[-1])


studinfo = ["1001","Rajesh",90,89,97]
print(studinfo[0::])
studinfo[1]="karthik"
print(studinfo)
studinfo.insert(5,"chennai");
print(studinfo)
studinfo.extend(["india"]); 
print(studinfo)
studinfo.append(8," Age=30");
print(studinfo)
"""
num = [25,30,55,90,89]
print("Maximum value=",max(num))

print("Minimum value=",min(num))
print("Sum of all numbers=",sum(num))
num = [25,30,55,90,89]
print("Maximum value=",max(num))
print("Minimum of values=",min(num))
print("sum of all numbers=",sum(num))
lst1 = []
lst1.append("Tiger")
lst1.append("Lion")
lst1.insert(1,"Elephant")
lst1.insert(0,"Heyna")
print("sorted list in alphbetical order",sorted(lst1))
empdata = [5001,"Irfan","Manager",["23,Newstreet","Chennai","India"]]
print(empdata[0])

studdata = {"stud1": {"english":95,"maths":100,"science":98}, "stud2": {"english":91,"maths":94,"science":92}}

studdata["stud1"]["social"] = "78"
studdata["stud2"]["social"] = "89"

print(studdata)


