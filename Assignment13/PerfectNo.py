######################################################
#    Write a program which accepts one number and    #
#    checks whether it is perfect number or not.     #
######################################################

def Perfect(No):

    Total = 0

    for i in range(1,No):
         if No % i == 0 :
            Total = Total + i

    if No > 0 and Total == No :
      print("Perfect number")
    else:
     print("Not a Perfect number")
                                               
def main():

    Num = int(input("Enter the Number : "))
   
    Perfect(Num)

if __name__ == "__main__":
    main()


 #6 is a perfect number because its proper divisors are 1, 2, and 3, and their sum is 6.  

