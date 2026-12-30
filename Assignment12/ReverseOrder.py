############################################################
#    Write a program which accepts one number and prints   #
#    that many numbers in reverse order.                   #
############################################################

def Reverse (Num):

    rev = 0

    while Num > 0 :
        Digit = Num % 10 
        rev = rev * 10 + Digit
        Num = Num // 10
    return rev


def main():

    Num = int(input("Enter the number : "))

    Result = Reverse(Num)
    print("Reverse Order is : ",Result)


if __name__ == "__main__":
    main()