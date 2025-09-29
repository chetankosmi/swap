# Prompt user to enter two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Display numbers before swapping
print("\nBefore Swap:")
print("num1 =", num1)
print("num2 =", num2)

# Swap the values
num1, num2 = num2, num1

# Display numbers after swapping
print("\nAfter Swap:")
print("num1 =", num1)
print("num2 =", num2)
