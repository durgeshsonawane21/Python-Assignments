#############################################################
#   Write a program which accepts one number and prints     # 
#   square of that number.                                  #
#############################################################

def Square(num):
    return num * num

No = int(input("Enter a number: "))

result = Square(No)

print("Square of", No, "is", result)