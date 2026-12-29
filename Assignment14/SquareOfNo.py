#############################################################################
#  Write a lambda function which accepts one number and returns square      #
#  of that number.                                                          #         
#############################################################################

Square = lambda num : num**2


def main():

    No = int(input("Enter the number : "))

    Result = Square(No)

    print("Square is :" ,Result)

if __name__ == "__main__":
    main()
