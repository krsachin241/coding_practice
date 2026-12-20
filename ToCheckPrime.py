# check the prime in given range

start = int(input('Enter your start range: '))
end = int(input('Enter you end range: '))

for i in range(start, end + 1):
    if i <= 1:
        continue
    
    is_prime = True
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            is_prime = False
            break
        
    if is_prime:
        print(i)

# Check the prime for given number

n = int(input("Enter your number to check prime : "))

if n <= 1:
    print("Not prime")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print(n, "is not prime")
            break
        
    else:
        print(n, "is prime number")
