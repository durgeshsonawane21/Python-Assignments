######################################################
#    Write a program which accepts one number and    #
#    prints binary equivalent.                       #
######################################################

def Binary(num):
    if num == 0:
        return "0"

    result = ""

    while num > 0:
        remainder = num % 2
        result = str(remainder) + result
        num = num // 2

    return result

def main():
    num = int(input("Enter a number : "))
    print("Binary equivalent is :", Binary(num))


if __name__ == "__main__":
    main()