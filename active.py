# Program to check if the entered age is correct and even or odd

age = input("Enter your age: ")

# Check if the input is a number
if age.isdigit():
    age = int(age)

    # Check for a valid age range
    if age <= 0:
        print("Error: Age must be greater than 0")
    elif age > 120:
        print("Error: Age entered is unrealistically high")
    else:
        print("Age entered is valid")

        # Check if the age is even or odd
        if age % 2 == 0:
            print("The age is even")
        else:
            print("The age is odd")
else:
    print("Error: Please enter numbers only")
