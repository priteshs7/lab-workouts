"""
age = int(input("Enter Age:"))

if age < 18:
    print("You are not eligible to vote")
else:
    print(" elgible to vote") n   
    

temp = int(input("Enter Temprature:"))

if temp >= 30:
    print("Its a summer Day")
elif temp  <= 25:
    print("Its rainy Day")
else:
    print("It mild day")

    
mark = int(input("Enter Mark:"))

if mark > 90:
    print("Grade A")
elif mark > 70:
    print("Grade B")
elif mark >= 50:
    print("Grade C")
else:
    print("Failed")

    
    
is_member = True
bill_amt = int(input("Enter Bill Amount:"))
disc_amt = 0
payment_type = "Cash"

if is_member:
    if payment_type == "Cash":
        if bill_amt > 5000:
            disc_amt = bill_amt * 10 /100
        else:
            disc_amt = bill_amt * 5 / 100
    elif payment_type == "UPI":
        disc_amt = bill_amt * 3 /100
    else:
        disc_amt = bill_amt * 2 / 100
else:
    print("Become a member to get a discount")

print("Bill Amount:", bill_amt)
print("Discount Amount:", disc_amt)
print("Amount to Pay:", bill_amt - disc_amt)

    
    
temp = int(input("Enter Temprature:"))

print("Its a Hot Day") if temp > 30 else print("Its not a Hot Day")

   
cnt = 0
n=int;
n=1,2,3,4,5
while cnt <=10:
    print(f"Value:{cnt}")
    cnt = cnt + 2
print("Completed") 

n = int(input("Enter the value to find the summation:"))
cnt = 1
sum = 0

while cnt <= n:
    print(f"{cnt} + {sum} = {cnt + sum}")
    sum = sum - cnt
    cnt = cnt + 1

print(f"Summation of {n} is {sum}")
"""
x = input("Enter Value1:")
y = input("Enter Value2:")

x = int(x)
y = int(y)
while not (x.isnumeric() and y.isnumeric()):
    
    print("Invalid Input..Enter Integer Value..")
    x = input("Enter Value1:")
    y = input("Enter Value2:")



if x > y:
    print(f"Greatest Value is {x}")
elif x < y:
    print(f"Greatest Value is {y}")
else:
    print("Both are Equal")



