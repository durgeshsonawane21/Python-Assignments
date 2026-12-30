#######################################################
#   Write a program which accepts one character and   #
#   checks whether it is vowel or consonant.          #
#######################################################


def CheckChar(chr):
    if chr.lower() in ['a','e','i','o','u']:
        print("Vowel")

    else:
        print("Consonant")


def main():

    char = input("Enter the Character : ")

    if len(char) == 1 and   char.isalpha():
        CheckChar(char)

    else:
        print("Please enter a single character ")
    


if __name__ == "__main__":
    main()