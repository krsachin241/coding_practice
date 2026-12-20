# using for loop
n = int(input("Enter your number to check factorial : "))
fact = 1

for i in range(1, n + 1):
    fact = fact * i
print(n, "factorial is", fact)

# using while loop
n = int(input("Enter your number to check factorial : "))

fact = 1
i = 1

while i <= n:
    fact = fact * i
    i += 1
    
print(n, "factorial is", fact)