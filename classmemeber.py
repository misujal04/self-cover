# class Students:
#     college="Imcc"

# s1=Students()
# print(s1)


class Students:
    college="Imcc"

    def info(self,Name,Roll_no):
        self.Name=Name
        self.Roll_no=Roll_no
        self.display()

    def display(self):
        print("Student name is ",self.Name)
        print("Student Rollno is ",self.Roll_no)
        print("Student College is ",self.college)

s1=s2=Students()
s1.info("Sujal",68)
Students.college="ModernCollege"
s2.info("om",52)
