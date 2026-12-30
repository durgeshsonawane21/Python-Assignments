############################################################
#   Write a program which accepts one number and prints    #
#   cube of that number.                                   #
############################################################


def Cube(num):
    return num * num * num

No = int(input("Enter a number: "))

result = Cube(No)

print("Cube of", No, "is", result)