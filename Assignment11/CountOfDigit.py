####################################################
#   Write a program which accepts one number and   #
#   prints count of digits in that number.         #
####################################################


def CountDigit(Num):
    Count = 0
    while Num > 0:
        Count = Count + 1
        Num = Num // 10
    return Count

def main():

    Value = int(input("Enter the Number :"))

    result = CountDigit(Value)
    print("Count of Digits in a Number is :",result)

if __name__ == "__main__":
    main()