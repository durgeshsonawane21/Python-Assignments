################################################################
#   Write a program which contains one function ChkGreater()   #
#   that accepts two numbers and prints the greater number.    #
################################################################


def ChkGreater(A,B):
    if A > B:
        return A
    else:
        return B
        
No1 = int(input("Enter first number: "))
No2 = int(input("Enter second number: "))

result = ChkGreater(No1,No2)

print("Greater number is:", result)
