#####################################################
#   Write a program which accepts one number and    #
#   prints factorial of that number.                #
#####################################################

def Factorial(No):
    if No < 0:
        return "Factorial is not defined for negative numbers"
    else:
        fact = 1
        for i in range(1, No + 1):
            fact = fact * i
    return fact

Num = int(input("Enter the number: "))
result = Factorial(Num)
print(result)