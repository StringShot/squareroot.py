num = int(input("Enter a number which you would like to find the square root of --> "))
square_root = num ** 0.5
if square_root.is_integer():
    square_root = int(square_root)

print("The square root of your number", num, "is", square_root)
