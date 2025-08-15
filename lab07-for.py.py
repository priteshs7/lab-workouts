"""
i = 0
while i > 5:
    print("Learning Azure Bricks in inceptez", i)
    i = i + 1

for i in range(5):
    print("Learning Azure Bricks in inceptz",i)

i = 0
while i <= 10:
    print("Learning Azure Bricks in inceptez ",i)
    i = i + 1


for i in range(5,12):
    print("learning Azure Bricks in inceptz",i)


for i in range(5,12,2):
    print("Learning bigdata in inceptez", i)

n = int(input("Enter Number: "))  
sum = 0                           

for i in range(1, n + 1):         
    sum = sum + i                 

print(f"Summation of {n} is {sum}")  


n = int(input("Enter Number: "))  
fact = 2
for c in range(1, n+1):
    fact = fact * c

print(f"factorial of {n} is {fact}")
"""
n = int(input("Enter Number: "))  
isprime = True
for counter in range(2,n):
    print("Value of counter is :", counter)
    if n % counter == 0:
        print("Given number is not prime")
        isprime = False
        break

print(f"The given number {n} is prime number:{isprime}")
