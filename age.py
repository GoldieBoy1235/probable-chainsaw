age = input("Enter your age: ")

if not age.isdigit():
    print("Error: Age must be a number.")
else:
    age = int(age)
    
    if age < 0:
        print("Error: Age cannot be negative.")
    elif age > 150:
        print("Error: Age is unrealistically high.")
    else:
        print("Your age is valid:", age)
