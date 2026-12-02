# Unit 3 Consolidate - Task 1
# Program to calculate the area of a rectangle.

def calculate_area():
    print("================================")
    print("     RECTANGLE AREA CALCULATOR")
    print("================================")

    try:
        length = float(input("Enter the length: "))
        width = float(input("Enter the width: "))

        if length <= 0 or width <= 0:
            print("Error: Length and width must be greater than zero.")
        else:
            area = length * width
            print("Length:", length)
            print("Width:", width)
            print("Area of rectangle:", area)

    except ValueError:
        print("Error: Please enter valid numeric values.")


if __name__ == "__main__":
    calculate_area()
