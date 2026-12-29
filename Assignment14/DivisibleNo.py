############################################################
#  Write a lambda function which accepts one number and    # 
#  returns True if divisible by 5.                         #
############################################################

Divisible = lambda num : num % 5 == 0


def main():

    No = int(input("Enter the number : "))

    Result = Divisible(No)

    if Result == True :
        print("It is divisible by 5")

    else:
        print("It is not divisible by 5")

if __name__ == "__main__":
    main()

