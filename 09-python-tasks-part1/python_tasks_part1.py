print("=================Task_1 Even or Odd ===================")

n = int(input("Enter the Number :"))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")


print("=================Task_2 The Bigger Number ===================")

x = int(input("Enter The First Number : "))
y = int(input("Enter The Second Number : "))

if x > y :
    print(f"The Bigger Number is {x} ")
elif y > x :
    print(f"The Bigger Number is {y} ")
else:
    print("The two numbers are equal ")

print("=================task_3 Positive Negative or Zero ===================")

a = int(input("Enter the Number :"))

if a > 0 : 
    print("The Number is Positive .")
elif a < 0 : 
    print("The Number is Negative .")
else :
    print("The Number is Zero")

print("=================task_4 Student Grade ===================")

score = int(input("Enter the Student Grade :"))

if score < 0 or score > 100 : 
    print("Error")
elif score >= 90 :
    print("A")
elif score >= 80 :
    print("B")
elif score >= 70 :
    print("C")
elif score >= 60 :
    print("D")
else:
    print("F")

print("=================task_5 Leap Year ===================")

z = int(input("Enter the year :"))

if ( z % 4 == 0 and z % 100 != 0 ) or (z % 400 == 0 ):
    print(f"{z} is a Leap Year")
else: 
    print(f"{z} is not a Leap Year")
