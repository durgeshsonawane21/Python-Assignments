def CheckDivisible(num):
    if num % 3 == 0 and num % 5 == 0:
        print("Divisible by  3 and 5")
    else:
        print("Not Divisible by 3 and 5")

No1 = int(input("Enter the number: "))

CheckDivisible(No1)