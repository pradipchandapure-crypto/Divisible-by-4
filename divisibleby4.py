# Pradip : Write a program to check the if the number is divisible by 4 or not

n = int(input("Enter the number : "))
a = n // 4

if (n % 4 == 0):
    print(f"The number {n} is divisible by 4")
    print(f"{n } / 4 = {a}")
else: 
    print(f"The number {n} is not divisible by 4")