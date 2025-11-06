def info(arr, choice, value=None):
    if choice == "add":
        print("Sum of array elements =", sum(arr))

    elif choice in ["array", "all"]:
        print("Array elements:", arr)

    elif choice == "greater":
        print(f"Numbers greater than {value}:", [x for x in arr if x > value])

    elif choice == "greater=":
        print(f"Numbers greater than or equal to {value}:", [x for x in arr if x >= value])

    elif choice == "less=":
        print(f"Numbers less than or equal to {value}:", [x for x in arr if x <= value])

    else:
        print("Invalid choice!")


# Main program
numbers = [10, 20, 5, 30, 15]

choice = input("Enter operation (add, array, all, greater, greater=, less=): ")

value = None
if choice in ["greater", "greater=", "less="]:
    value = int(input("Enter value: "))

# Call method
info(numbers, choice, value)
