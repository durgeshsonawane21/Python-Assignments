############################################################
#    Write a program which accepts one number and prints   #
#    that many numbers starting from 1.                    #
############################################################


def Starting (No):

    for i in range(1,No+1):
         print( i ,end = " ") 

def main():

    Num = int(input("Enter the number : "))

    Starting(Num)


if __name__ == "__main__":
    main()