class Student:
  num_of_student = 0
  def __init__(self ,name ,age ,courses):
      self.name = name
      self.age = age
      self.courses = courses
      Student.num_of_student +=1
      
  def describe(self):
      print(f"my name is : {self.name} , and my age is : {self.age} ")
    
Student_1 = Student("Ali" ,19 ,[ 'cs' , 'python' ])
Student_2 = Student("Ali" ,19 ,[ 'cs' , 'python' ])
Student_3 = Student("Mohamed" ,18 ,[ 'cs' , 'python' ])

print(Student_1.name,Student_2.age,Student_3.courses)

Student_1.name = "marim"
Student_2.age = 20
Student_3.courses = ['art','design']

print(Student_1.name,Student_2.age,Student_3.courses)

print(Student.num_of_student)

Student_1.describe()
Student_3.describe()
