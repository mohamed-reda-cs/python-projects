my_list = [100,200,300,400]

for item in my_list:
  print (item)

print ("-"*30)

for i in range(len(my_list)):
  print(my_list[i])

print ("-"*30)

contener = 0
while (contener < len(my_list)):
  print (my_list[contener])
  contener +=1
  
print ("-"* 30)  

num = int(input("Enter your number : "))
def check_number(num):
   if num > 0:
       print("positive")
   elif num ==0:
       print("zero")
   else:
       print("negative")
check_number(num)
