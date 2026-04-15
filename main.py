# Simple Calculator v1.0 
# Developed by mmarusin32

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(f"Result sum: {num1 + num2}")
print(f"Result sub: {num1 - num2}")
print(f"Result mult: {num1 * num2}")
print(f"Result exp: {num1 ** num2}")

# Security check: zero division protection
if num2 != 0:
    print(f"Result div: {num1 / num2}")
else:
    print("Result div: Error (Division by zero)")

print("\nTask complete!")
