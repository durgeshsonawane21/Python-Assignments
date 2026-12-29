##################################################################
#  Write a lambda function which accepts one number and returns  #
#  True if number is even otherwise False.                       #
##################################################################

Even = lambda num : num % 2 == 0


def main():

    No = int(input("Enter the number : "))

    Result = Even(No)

    if Result == True :
        print("It is even number")

    else:
        print("It is not even number")

if __name__ == "__main__":
    main()