from math import factorial

n=int(input("Input a number:"))
if n < 0:
    print("Error!")
elif n == 1:
    print("Factorial of 0 is: 1")
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *=i
    print(f"Factorial of {n} is: {factorial}")

