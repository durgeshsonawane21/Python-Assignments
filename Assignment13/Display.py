#############################################################
#   Write a program which accepts marks and displays grade. #
#############################################################

def Grade(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    marks = float(input("Enter marks : "))

    if 0 <= marks <= 100:
        Grade(marks)
    else:
        print("Please enter marks between 0 and 100")


if __name__ == "__main__":
    main()
    