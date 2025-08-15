


s1 = "Inceptez Technologies"
s2 = 'Inceptez Technologies'

s3 = "'Inceptez' Technologies"
print(s3)
s4 = '"Inceptez" Technologies'
print(s4)
n = "123"
s1 = "Inceptez"
s2 = "Technologies"
print(s1,s2,"Chennai",end="")
strdata = "this IS test Data"
print("Convert to Upper Case:",strdata.upper())
print("Check upper:",strdata.isupper())

print("Convert to lower Case:",strdata.lower())

print("Check lower:",strdata.islower())

print("Check numeric:",strdata.isnumeric())

print(strdata.isalpha())

print(strdata.isalnum())
print("Length of the string is", len(strdata))
strdata = "this IS test Data"

print("get no of occurances:",strdata.count("s"))

print("Starts with :",strdata.startswith("r"))

print("Ends with :",strdata.endswith("a"))
strdata = "this IS test Data"

s1 = strdata.split(" ")


print("Split Output:",s1)

s2 = "".join(s1)

print("Joining the string into one single string:", s2)
empdata = "1001,Karthik,Manager,Hyderabad"

empinfo = empdata.split(",")

print(empinfo)
print("Empid:" ,empinfo[0])
print("EmpName:",empinfo[1])
print("EmpDesignation:",empinfo[2])
print("EmpCity:",empinfo[3])

print(empinfo[2])

orgname = "Inceptez"

print("Index 0:",orgname[0])
print("Index 1:",orgname[1])
print("Index 2:",orgname[2])
print("Index 3:",orgname[3])
print("Index 4:",orgname[4])
print("Index 5:",orgname[5])
print("Index 6:",orgname[6])
print("Index 7:",orgname[7])
n = len(orgname)
print(n)
print(orgname[1:5])
print(orgname[0:6])
print(orgname[2:7])
print(orgname[-8:])
print(orgname[-8:-1])