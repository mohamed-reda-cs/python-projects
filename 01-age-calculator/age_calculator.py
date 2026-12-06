# ==========================================
# Age Calculator Practice Task
# ==========================================

# 1. استقبال اسم المستخدم وتخزينه في متغير
name = input("Enter your name: ")

# 2. استقبال عمر المستخدم كقيمة نصية وتحويله إلى رقم صحيح (integer)
age = int(input("Enter your age: "))

# 3. حساب عمر المستخدم في العام القادم بإضافة 1
age = age + 1

# 4. طباعة اسم المستخدم والنتيجة النهائية باستخدام f-string
print(f"Your Name: {name}") 
print(f"Your age next year: {age}")
