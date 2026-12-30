##########################################################
#   Write a program which accepts one number and checks  #
#   whether it is palindrome or not.                     #
##########################################################

def Palindrome(Num):
    Temp = Num
    Rev = 0

    while Num > 0:
        Digit = Num % 10
        Rev = (Rev * 10) + Digit
        Num = Num // 10

    if Temp == Rev:
        return True
    else:
        return False

    

def main():

    Value = int(input("Enter the Number :"))

    if Palindrome(Value):
        print(Value ,"is a Palindrome Number")
    else:
        print(Value ,"is not a Palindrome Number")

    

if __name__ == "__main__":
    main()