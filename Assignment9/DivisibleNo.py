###########################################################
#   Write a program which accepts one number and checks   #
#   whether it is divisible by 3 and 5.                   #
###########################################################

def CheckDivisible(num):
    if num % 3 == 0 and num % 5 == 0:
         return True
    else:
         return False

No1 = int(input("Enter the number: "))

result = CheckDivisible(No1)

if result == True:
    print("Divisible by  3 and 5")
else:
     print("Not divisible by 3 and 5")