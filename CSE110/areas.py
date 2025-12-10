import math

# Square
# Ask user for information (Repeat for the others)
side = float(input("What is the length of a side of the Square? "))
# Calculate (Repeat for the others)
area = side ** 2
# Display result (Repeat for the others)
print(f"The Area of the Square is: {area:.2f}")

# Rectangle
rectangle_length = float(input("What is the Length of the Rectangle? "))
rectangle_width = float(input("What is the Width of the Rectangle? "))

rectangle = rectangle_length * rectangle_width
print(f"The Area of the Rectangle is: {rectangle:.2f}")

# Circle
radius = float(input("What is the radius of the Circle? "))

circle = math.pi * radius ** 2
print(f"The Area of the Circle is: {circle:.2f}")