# Function to calculate area of a square
def area_of_square(side_length):
    return side_length ** 2

# Example usage
side = float(input("Enter the length of the square's side: "))
area = area_of_square(side)
print(f"The area of the square is: {area}")
