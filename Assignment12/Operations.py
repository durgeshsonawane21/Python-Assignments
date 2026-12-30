############################################################
#   Write a program which accepts two numbers and prints   #
#   addition, subtraction, multiplication and division.    #
############################################################


def Add(Num1,Num2):
    return Num1 + Num2

def Sub(Num1,Num2):
    return Num1 - Num2

def Multi(Num1,Num2):
    return Num1 * Num2

def Divi(Num1,Num2):
    return Num1 / Num2


def main():

    No1 = int(input("Enter the first number: "))
    No2 = int(input("Enter the second number: "))

    result1 = Add(No1,No2)
    print("Addition is :",result1)

    result2 = Sub(No1,No2)
    print("Subtraction is :",result2)

    result3 = Multi(No1,No2)
    print("Multiplication is :",result3)

    result4 = Divi(No1,No2)
    print("Division is :",result4)

    


if __name__ == "__main__":
    main()