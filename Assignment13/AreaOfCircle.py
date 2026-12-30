#########################################################
#   Write a program which accepts radius of circle and  #
#   prints area of circle.                              #
#########################################################

def AreaOfCircle(Rad):
    area = 3.14 * Rad * Rad
    return area

def main():

    Radius = float(input("Enter the radius of the circle: "))

    result = AreaOfCircle(Radius)
    print("The area of the circle is:", result)


if __name__ == "__main__":
    main()