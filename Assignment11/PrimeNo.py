#####################################################
#   Write a program which accepts one number and    #
#   checks whether it is prime or not.              #
#####################################################

def Prime(No):
   if No <= 1:
      return False

   for i in range(2,No):
     if  No%i == 0:
      return False

   return True
      
   


def main():
   
  Value = int(input("Enter the Number :"))

  if Prime(Value):
     print( Value ,"is a prime Number")

  else:
     print(Value ,"is not a prime Number")

  


if __name__ == "__main__":
    main()