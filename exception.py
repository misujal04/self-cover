# class Exception:
#     def div(self,a,b):
#         try:
#             print("a"+"b")
#         except:
#             print("This is No possible")
#         return "Task is Done"
# a=Exception()
# print(a.div(10,0))


# class Exception:
#     def div(self,a,b):
#         try:
#             # x=int("Hello")
#             print(a/b)
#             if a<100:
#                 raise ZeroDivisionError("A should be greater than 100")
#         except ValueError as e:
#              print("valueError",e)
#         except ZeroDivisionError as a:
#             print("TypeError",a)

#         else:
#             print("right input")

# a=Exception()
# a.div(10,10)


# class InvalidAgeError(Exception):
#     def age(self,age):
#         try:
#             if age<18:
#                 raise InvalidAgeError("Not Eligible")
#             print("Eligbible")
#         except InvalidAgeError as a:
#             print("Error",a)

#         print("Program completed")

# s1=InvalidAgeError()
# s1.age(10)


class InsufficentBlance(Exception):
    balance=int(input("Enter the bank blance"))
    withdrawal=int(input("Enter the amount to Withdrawal"))

    def tally(self):
        try:
            if self.withdrawal>self.balance:
                raise InsufficentBlance("InsufficentBlance")
            self.balance=self.balance-self.withdrawal
            print("Withdrawal done succesful")
            print("Account blance is ",self.balance)

        except InsufficentBlance as i:
            print("Error",i)
        finally:
            print("visit Again")
s1=InsufficentBlance()
s1.tally()