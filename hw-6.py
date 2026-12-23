num = int(input("Enter a number: "))

sign = -1 if num < 0 else 1
num = abs(num)
reversed_num = 0

while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    num //= 10

reversed_num *= sign
print("Reversed number:", reversed_num)
