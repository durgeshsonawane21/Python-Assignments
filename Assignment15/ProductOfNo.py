###############################################################################
#   Write a lambda function using reduce() which accepts a list of numbers    #
#   and returns the product of all elements.                                  #
###############################################################################

from functools import reduce

Product = lambda A,B : A * B

def main():
    Data = []

    num = int(input("How many numbers do you wants to enter : "))

    for i in range(num):
        Value = int(input("Enter the Number : "))
        Data.append(Value)

    RData = reduce(Product,Data)
    print("The product of all elements is : ",RData)




if __name__ == "__main__":
    main()