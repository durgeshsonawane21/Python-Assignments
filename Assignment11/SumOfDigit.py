######################################################
#   Write a program which accepts one number and     #
#   prints sum of digits.                            #
######################################################


def SumOfDigit(Num):
    Sum = 0
    while Num > 0:
        Digit = Num % 10
        Sum = Sum + Digit
        Num = Num // 10
    return Sum

def main():

    Value = int(input("Enter the Number :"))

    result = SumOfDigit(Value)
    print("Sum of Digits in a Number is :",result)

if __name__ == "__main__":
    main()