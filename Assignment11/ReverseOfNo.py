###################################################
#   Write a program which accepts one number and  #
#   prints reverse of that number.                #
###################################################

def ReverOfNo(Num):
    No = 0
    while Num > 0:
        Digit = Num % 10
        No = (No * 10) + Digit
        Num = Num // 10
    return No

def main():

    Value = int(input("Enter the Number :"))

    result = ReverOfNo(Value)
    print("Reversed Number is :",result)

if __name__ == "__main__":
    main()