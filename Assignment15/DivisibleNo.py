# #############################################################################
#    Write a lambda function using filter() which accepts a list of numbers   #
#    and returns a list of numbers divisible by both 3 and 5.                 #
###############################################################################

Divisible  = lambda num  : (num % 3 == 0 and num % 5 == 0)

def main():

    Data = []

    Num = int(input("How many numbers do you wants to enter : "))

    for i in range(Num):
        Value = int(input("Enter the Number : "))
        Data.append(Value)

    print("Input data :",Data)

    FData = list(filter(Divisible,Data))
    print("The list of numbers divisible by both 3 and 5 is : ",FData)


if __name__ == "__main__":
    main()
