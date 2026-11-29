# import time
# def task1():
#     print("Task1 started")
#     time.sleep(2)
#     print("Task1 Completed")

# def task2():
#     print("Task2 started")
#     time.sleep(2)
#     print("Task2 Completed")
# task1()
# task2()



# import threading
# import time
# def greet():
#     time.sleep(1)
#     print("Hello from the thread")

# t1=threading.Thread(target=greet)
# t1.start()
# print("main program start")


# import threading
# import time

# def task1():
#     print("Task1 started")
#     time.sleep(2)
#     print("Task2 completed")

# def task2():
#     print("Task2 started")
#     time.sleep(2)
#     print("Task2 completed")

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)
# t1.start()
# t2.start()

# t1.join()

# print("All task are completed")

# import threading
# import time
# def greet():
#     print("Hello form the thread")
#     time.sleep(1)
# t1= threading.Thread(target=greet)
# t1.start()
# #greet()
# print("Main program")

# import threading
# import time

# def greet():
#     print("Child Thread:", threading.current_thread().name)
#     time.sleep(2)
#     print("Child Thread finished")

# print("Main Thread:", threading.current_thread().name)

# t1 = threading.Thread(target=greet, name="MyThread")

# t1.start()

# print("\nMain program continues")

# t1.join()

# print("Main program finished")

# import threading
# def greet(name,age):
#     print("Hello",name,age)
# t1=threading.Thread(target=greet,args=("Aarav","prasad"))
# t1.start()

# import threading

# counter = 0

# def increase_counter():
#     global counter
#     for _ in range(100000):
#         counter += 1

# t1 = threading.Thread(target=increase_counter)
# t2 = threading.Thread(target=increase_counter)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("Counter:", counter)


# import threading

# lock = threading.Lock()

# def task():
#     lock.acquire()
#     try:
#         print("Inside locked section")
#     finally:
#         lock.release()

# t1=threading.Thread(target=task)
# t1.start()


# import threading
# import time
# def task1():
#     print("Task1 started")
#     time.sleep(2)
#     print("Task1 Completed")

# def task2():
#     print("Task2 started")
#     time.sleep(2)
#     print("Task2 Completed")

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()


# import threading
# def display_student(name,roll_number):
#     print("Student name is ",name)
#     print("Studnet roll_number is ",roll_number)
# t1=threading.Thread(target=display_student,args=("Sujal",18))
# t1.start()


# import time
# import threading
# def download_file():
#     print("downlad file started")
#     time.sleep(1)
#     print("Download file completed")

# def send_email():
#     print("Email is on the way")
#     time.sleep(2)
#     print("Email send succefully")

# def generate_report():
#     print("report started")
#     time.sleep(3)
#     print("report generated")

# t1=threading.Thread(target=download_file)
# t2=threading.Thread(target=send_email)
# t3=threading.Thread(target=generate_report)

# t1.start()
# t2.start()
# t3.start()

# t1.join()
# t2.join()
# t3.join()

# import threading
# counter=0
# def increase_counter():
#     global counter
#     for _ in range(1000):
#         counter+=1
#     print(counter)
# t1=threading.Thread(target=increase_counter)
# t2=threading.Thread(target=increase_counter)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("Counter",counter)

# import threading
# lock=threading.Lock()

# def task():
#     lock.acquire()
#     try:
#         print("Inside locked section")
#     finally:
#         lock.release()
# t1=threading.Thread(target=task)
# t2=threading.Thread(target=task)
# t1.start()
# t2.start()

# import threading
# import time
# def task1():
#     num=input("Enter the number ")
#     print(num)
# def task2():
#     time.sleep(2)
#     print("\bro enter fast")

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

import time
import threading
lock=threading.Lock()
def task1():
    lock.acquire()
    print("Enter the lock")
    time.sleep(2)
    lock.release()


t1=threading.Thread(target=task1)
t2=threading.Thread(target=task1)
t1.start()
t2.start()
