###############################################################################
#   Write a lambda function using reduce() which accepts a list of numbers    #
#   and returns the minimum element.                                          #
###############################################################################

from functools import reduce

Minimum = lambda A,B : A if (A < B)  else B

def main():
    Data = []

    num = int(input("How many numbers do you wants to enter : "))

    for i in range(num):
        Value = int(input("Enter the Number : "))
        Data.append(Value)

    RData = reduce(Minimum,Data)
    print("The minimum element is : ",RData)




if __name__ == "__main__":
    main()