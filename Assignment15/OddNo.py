#############################################################################
#   Write a lambda function using filter() which accepts a list of numbers  #
#   and returns a list of odd numbers.                                      #
#############################################################################

Odd  = lambda num  :  num % 2 != 0

def main():

    Data = []

    Num = int(input("How many numbers do you wants to enter : "))

    for i in range(Num):
        Value = int(input("Enter the Number : "))
        Data.append(Value)

    print("Input data :",Data)

    FData = list(filter(Odd,Data))
    print("The list of odd number is : ",FData)


if __name__ == "__main__":
    main()
