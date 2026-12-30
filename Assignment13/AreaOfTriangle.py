################################################
#   Write a program which accepts length and   #
#   width of rectangle and prints area.        #
################################################

def AreaOfTriangle(length, width):
    Area = 0.5 * length * width
    return Area

def main():
    len = float(input("Enter the length of the triangle: "))
    wid = float(input("Enter the width of the triangle: "))

    result = AreaOfTriangle(len, wid)
    print("The area of the triangle is:", result)


if __name__ == "__main__":
    main()