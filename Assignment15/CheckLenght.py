############################################################################# 
#   Write a lambda function using filter() which accepts a list of strings  #
#   and returns a list of strings having length greater than 5.             #
#############################################################################

CheckLength = lambda str  :  len(str) > 5

def main():
    Data = []

    num = int(input("How many strings do you wants to enter : "))

    for i in range(num):
        Value = str(input("Enter the string : "))
        Data.append(Value)
        

    
    print("Input data :",Data)

    MData = list(filter(CheckLength,Data))
    print("The list of strings having length greater than 5 is : ",MData)


if __name__ == "__main__":
    main()
