####################################################################
#  Write a lambda function which accepts two numbers and returns   #
#  minimum number.                                                 #
####################################################################

Minimum = lambda A,B:  A if  (A < B ) else  B 

def main():

    No1 = int(input("Enter fist the number : "))
    No2 = int(input("Enter second the number : "))

    Result = Minimum(No1,No2)

    print("Minimum Number is :" ,Result)

if __name__ == "__main__":
    main()