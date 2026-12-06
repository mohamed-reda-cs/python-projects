# ==========================================
# Python Practice Tasks Solutions
# ==========================================

# ------------------------------------------
# Task 1: Hello Card
# Condition: Print your name, age, and city, each on its own line, using print().
# Input Example: None (Uses fixed values)
# ------------------------------------------
print("Task 1 Output:")

print("Your Name")
print("Your Age")
print("Your City")

print("-" * 30)

# ------------------------------------------
# Task 2: Variable Swap
# Condition: Create two variables a=5 and b=9. Swap their values without using a third variable, then print both.
# Input Example: None (Uses fixed values a=5, b=9)
# ------------------------------------------
print("Task 2 Output:")

a = 5
b = 9
a, b = b, a
print(f"a = {a}, b = {b}")

print("-" * 30)

# ------------------------------------------
# Task 3: Personal Greeting
# Condition: Ask the user for their first name and last name using input(), then print a greeting such as: Welcome, Sara Ahmed!
# Input Example: 
#   Enter your first name: Sara
#   Enter your last name: Ahmed
# ------------------------------------------
print("Task 3 Output:")
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
print(f"Welcome, {first_name} {last_name}!")
print("-" * 30)

# ------------------------------------------
# Task 4: Rectangle Calculator
# Condition: Read the length and width of a rectangle (as numbers), then print its area and perimeter.
# Input Example: 
#   Enter the length: 5
#   Enter the width: 3
# ------------------------------------------
print("Task 4 Output:")
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))
area = length * width
perimeter = 2 * (length + width)
print(f"Area: {area}, Perimeter: {perimeter}")

print("-" * 30)

# ------------------------------------------
# Task 5: Temperature Converter
# Condition: Read a temperature in Celsius and print it in Fahrenheit using F = C * 9/5 + 32.
# Input Example: 
#   Enter temperature in Celsius: 25
# ------------------------------------------
print("Task 5 Output:")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"Temperature in Fahrenheit: {fahrenheit}")

print("-" * 30)

# ------------------------------------------
# Task 6: Time Splitter
# Condition: Read a number of seconds and print how many whole hours, remaining minutes, and remaining seconds it equals.
# Input Example: 
#   Enter number of seconds: 10000
# ------------------------------------------
print("Task 6 Output:")
total_seconds = int(input("Enter number of seconds: "))
hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60
print(f"Hours: {hours}, Minutes: {minutes}, Seconds: {seconds}")

print("-" * 30)

# ------------------------------------------
# Task 7: String Playground
# Condition: Read a sentence from the user, then print its length, uppercase, lowercase, and with every space replaced by a dash (-).
# Input Example: 
#   Enter a sentence: Hello World from Python
# ------------------------------------------
print("Task 7 Output:")
sentence = input("Enter a sentence: ")
print("Length:", len(sentence))
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Replaced spaces:", sentence.replace(" ", "-"))

print("-" * 30)

# ------------------------------------------
# Task 8: Slice Master
# Condition: Given the string "Programming", print the first 3 characters, last 4 characters, reversed ([::-1]), and every second character.
# Input Example: None (Uses string "Programming")
# ------------------------------------------
print("Task 8 Output:")

text = "Programming"
print("First 3:", text[:3])
print("Last 4:", text[-4:])
print("Reversed:", text[::-1])
print("Every second:", text[::2])

print("-" * 30)

# ------------------------------------------
# Task 9: Formatted Receipt
# Condition: Read an item name, a price, and a quantity. Print a receipt line using an f-string, including the total rounded to 2 decimals with round().
# Input Example: 
#   Enter item name: Apple
#   Enter price: 2.5
#   Enter quantity: 4
# ------------------------------------------
print("Task 9 Output:")
item_name = input("Enter item name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
total = round(price * quantity, 2)
print(f"Item: {item_name} | Price: {price} | Quantity: {quantity} | Total: {total}")

print("-" * 30)

# ------------------------------------------
# Task 10: List Basics
# Condition: Create a list of 5 favorite foods. Print the first item, last item, length, and the middle three items using slicing.
# Input Example: None (Uses list: ["Pizza", "Burger", "Pasta", "Sushi", "Tacos"])
# ------------------------------------------
print("Task 10 Output:")

foods = ["Pizza", "Burger", "Pasta", "Sushi", "Tacos"]
print("First item:", foods[0])
print("Last item:", foods[-1])
print("Length:", len(foods))
print("Middle three:", foods[1:4])

print("-" * 30)

# ------------------------------------------
# Task 11: List Editor
# Condition: Start with nums=[10, 20, 30]. Append 40, insert 15 at index 1, remove 30, print after each change, and finish by sorting in reverse.
# Input Example: None (Uses initial list [10, 20, 30])
# ------------------------------------------
print("Task 11 Output:")

nums = [10, 20, 30]
nums.append(40)
print("After append 40:", nums)
nums.insert(1, 15)
print("After insert 15 at index 1:", nums)
nums.remove(30)
print("After removing 30:", nums)
nums.sort(reverse=True)
print("Sorted in reverse:", nums)

print("-" * 30)

# ------------------------------------------
# Task 12: Mini Statistics
# Condition: Read 5 numbers one by one, store in a list, then print the list, sum, min, max, and average.
# Input Example: 
#   Enter number 1: 10
#   Enter number 2: 20
#   Enter number 3: 30
#   Enter number 4: 40
#   Enter number 5: 50
# ------------------------------------------
print("Task 12 Output:")

numbers = []
for i in range(5):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)
print("List:", numbers)
print("Sum:", sum(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Average:", sum(numbers) / len(numbers))

print("-" * 30)
