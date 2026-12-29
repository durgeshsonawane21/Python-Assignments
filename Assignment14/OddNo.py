##################################################################
#  Write a lambda function which accepts one number and returns  #
#  True if number is odd otherwise False.                        #
##################################################################

Odd = lambda num : num % 2  != 0


def main():

    No = int(input("Enter the number : "))

    Result = Odd(No)

    if Result == True :
        print("It is odd number")

    else:
        print("It is not odd number")

if __name__ == "__main__":
    main()