####################################################
#   Write a program which accepts one number and   #
#   prints its factors.                            #
####################################################


def Factors(No):
    print("Factors are : ", end = "")

    for i in range(1,No+1):
        if No % i == 0:
         print( i ,end = " ") 

def main():

    Num = int(input("Enter the number : "))

    Factors(Num)


if __name__ == "__main__":
    main()