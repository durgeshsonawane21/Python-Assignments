##########################################################################
#  Write a lambda function using map() which accepts a list of numbers   #
#  and returns a list of squares of each number.                         #
##########################################################################

Square  = lambda num  :  num**2

def main():

    # Data = list(map(int,input("Enter the numbers seperated by space : ").split()))

    Data = []

    Num = int(input("How many numbers do you wants to enter : "))

    for i in range(Num):
        Value = int(input("Enter the number: "))
        Data.append(Value)
        

    
    print("Input data :",Data)

    MData = list(map(Square,Data))
    print("The list of squares of each number is : ",MData)


if __name__ == "__main__":
    main()
