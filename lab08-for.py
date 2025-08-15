"""

n = int(input("Enter a number: "))
isprime = True

for counter in range(2, n):
    print("Value of counter is:", counter)
    if n % counter == 0:
        print("Given number is composite number")
        isprime = False
        break

if isprime:
    print("Given number is prime")

print(f"The given number {n} is prime number:{isprime}")

"""

for i in range(1,3):
    print(f"i value:{i}")
    for j in range(1,3):
        print(f"\tj value:{j}")
        for k in range(1,3):
            print(f"\t\tk value:{k}")

