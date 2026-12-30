#####################################################
#   Write a program which accepts one number and    #
#   prints all odd numbers till that number.        #
#####################################################

def OddNo(No):
    for i in range(1, No + 1):
        if i % 2 != 0:
            print(i, end = " ")

Num = int(input("Enter the number: "))
OddNo(Num)