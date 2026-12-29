##########################################################
#  Write a lambda function which accepts three numbers   #
#  and returns largest number.                           #
##########################################################

Largest = lambda A,B,C :  A if  (A > B and A > C)  else  B if B > C  else C      # : max(A,B,C)

def main():

    No1 = int(input("Enter fist the number : "))
    No2 = int(input("Enter second the number : "))
    No3 = int(input("Enter third the number : "))


    Result = Largest(No1,No2,No3)

    print("Largest Number is :" ,Result)

if __name__ == "__main__":
    main()