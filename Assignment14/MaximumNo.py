##################################################################
#  Write a lambda function which accepts two numbers and returns #
#  maximum number.                                               #
##################################################################

Maximum = lambda A,B:  A if  (A > B ) else  B 

def main():

    No1 = int(input("Enter fist the number : "))
    No2 = int(input("Enter second the number : "))

    Result = Maximum(No1,No2)

    print("Maximum Number is :" ,Result)

if __name__ == "__main__":
    main()