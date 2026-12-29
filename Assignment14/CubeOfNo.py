#############################################################################
#  Write a lambda function which accepts one number and returns cube of     #
#  that number.                                                             #         
#############################################################################

Cube = lambda num : num**3


def main():

    No = int(input("Enter the number : "))

    Result = Cube(No)

    print("Cube is :" ,Result)

if __name__ == "__main__":
    main()