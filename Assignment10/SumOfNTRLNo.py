#####################################################
#   Write a program which accepts one number and    #
#   prints sum of first N natural numbers.          #
#####################################################

def SumofNaturalNo(n):
    total = 0
    for i in range(1, n+1):
        total = total + i

    return total


Num = int(input("Enter the number: "))

result = SumofNaturalNo(Num)

print(result)
     