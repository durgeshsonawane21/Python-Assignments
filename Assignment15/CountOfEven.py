###############################################################################
#   Write a lambda function using filter() which accepts a list of numbers    #
#   and returns the count of even numbers.                                    #
###############################################################################

Even  = lambda num  :  num % 2 == 0

def main():

    Data = []

    Num = int(input("How many numbers do you wants to enter : "))

    for i in range(Num):
        Value = int(input("Enter the Number : "))
        Data.append(Value)

    print("Input data :",Data)

    FData = list(filter(Even,Data))
    print("The count of even number is : ",len(FData))


if __name__ == "__main__":
    main()
