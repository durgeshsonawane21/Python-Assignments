######################################################
#   Write a program which accepts one number and.    #
#   prints all even numbers till that number.        #
######################################################

def EvenNo(No):
    for i in range(1, No + 1):
        if i % 2 == 0:
            print(i, end = " ")
            
Num = int(input("Enter the number: "))

EvenNo(Num)
