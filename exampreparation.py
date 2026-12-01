# class BankAccount:
#     def __init__(self):
#         self.__balance = 10000

#     def get_balance(self):
#         return self.__balance

#     def set_balance(self,amount):
#         if amount>=0:
#             self.__balance=amount
#         else:
#             print("Invalid balance")
# s1=BankAccount()

# s1.set_balance(5000)
# print(s1.get_balance())




#getter Setter
# class Room:
#     def __init__(self):
#         self.__marks=85
#     def get_marks(self):
#         return self.__marks
#     def set_marks(self,marks):
#         if marks<0 or marks>100:
#             print("Invalid marks")
#         else:
#             self.__marks=marks

# s1=Room()
# s1.set_marks(99)
# print(s1.get_marks())


# class Employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary

#     def HRA(self):
#         total=self.salary*20/100
#         return total

#     def DA(self):
#         total=10/100*self.salary
#         return total

#     def total_salary(self):
#         total=self.HRA()+self.DA()+self.salary
#         return total

#     def show(self):
#         print(self.name)
#         print(self.salary)

# s1=Employee("Sujal",1500000)
# print(s1.HRA())
# print(s1.DA())
# print(s1.total_salary())
# print(s1.show())




#this topic is container class/delegation/compostition
# list of self.students is not print instread of that address is printing


# class Student:
#     def __init__(self, name):
#         self.name = name


# class College:
#     def __init__(self):
#         self.students = []

#     def add_student(self, student):
#         student=Student(student)
#         self.students.append(student)

#     def display(self):
#         # for s in self.students:
#         print(self.students)


# # s1 = Student("Sujal")
# # s2 = Student("Rahul")

# c1 = College()

# c1.add_student("Sujal")
# c1.add_student("Shivam")
# c1.display()


# class Teacher:
#     def __init__(self,name,subject):
#         self.name=name
#         self.subject=subject
#     def info(self):
#         print(self.name,self.subject)
        
# class Department:
#     def __init__(self):
#         self.techers=[]

#     def add_teachers(self,name,):
#         self.techers.append(name)

#     def display(self):
#         for i in self.techers:
#             i.info()

# d1=Department()
# t1=Teacher("sujal","Python")
# d1.add_teachers(t1)
# d1.display()

# import random
# import datetime
# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#         self.college_name='Imcc'

#     def collegename(self):
#         self.college_name=input("enter the college name")
#         self.rollnumber=random.randint(1,100)
#         self.currentdate=datetime.date.today()

#     def display(self):
#         print(self.name)
#         print(self.marks)
#         print(self.college_name)
#         print(self.rollnumber)
#         print(self.currentdate)

# s1=Student("Sujal",22)
# s1.collegename()
# s1.display()

# import datetime

# date = datetime.datetime.strptime("01-12-2026", "%d-%m-%Y")

# print(date)
# from functools import reduce
# from random import randint
# import datetime

# li=[45, 78, 32, 90, 65, 25, 88]

# result=map(lambda x : x+5,li)
# print(list(result))

# result=filter(lambda x:x>=40,li)
# print(list(result))

# result=filter(lambda x:x>=35,li)
# result=list(result)

# passs=reduce(lambda x,y:x+y,result)
# print(passs)

# rollnumber=randint(1,100)
# print(rollnumber)

# todaydate=datetime.datetime.today()
# print(todaydate)
# import Student
# print(student.student_info())



import asyncio
async def student1():
    print("Student1 Started")
    await asyncio.sleep(3)
    print("Student1 Completed")



async def student2():
    print("Student2 Started")
    await asyncio.sleep(2)
    print("Student2 Completed")

async def main():
    await asyncio.gather(student1(),student2())
asyncio.run(main())


# class Student:
#     def __init__(self, marks):
#         self.marks = marks

#     def __add__(self, other):
#         return self.marks + other.marks


# s1 = Student(80)
# s2 = Student(90)


# print(s1+s2)
