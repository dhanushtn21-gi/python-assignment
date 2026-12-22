# Accept an integer from the user
num = int(input("Enter an integer: "))

# 1. Check whether the number is even or odd
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 2. Check whether the number is prime
if num <= 1:
    print("Not a Prime Number")
else:
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print("Prime Number")
    else:
        print("Not a Prime Number")

# 3. Display the reverse of the number
temp = abs(num)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if num < 0:
    reverse = -reverse

print("Reverse of the number:", reverse)

# 4. Calculate the sum of its digits
temp = abs(num)
sum_digits = 0

while temp > 0:
    digit = temp % 10
    sum_digits = sum_digits + digit
    temp = temp // 10

print("Sum of digits:", sum_digits)

# 5. Check whether the number is a palindrome
if num >= 0 and num == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")
