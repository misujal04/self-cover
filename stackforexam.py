# class Stack:
#     def __init__(self):
#         self.stack=[]

#     def push(self,element):
#         self.stack.append(element)

#     def pop(self):
#         self.stack.pop()

#     def display(self):
#         print(self.stack)

#     def peek(self):
#         print(self.stack[-1])

#     def isEmpty(self):
#         if len(self.stack)==0:
#             print("Stack is Empty")

#     def size(self):
#         print(len(self.stack))
# s1=Stack()
# s1.push(10)
# s1.push(20)
# s1.push(30)
# s1.push(40)
# s1.push(50)
# s1.display()
# s1.peek()

class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class Stack:
    def __init__(self):
        self.top=None
        self.size=0

    def push(self,new_node):
        new_node=Node(new_node)
        new_node.next=self.top
        self.top=new_node
        return self.top

    def display(self):
        current=self.top
        while current is not None:
            print(current.data)
            current=current.next
        

    def pop(self):
        if self.top is None:
            print("Stack is Empty")
        temp=self.top.next
        self.top=temp

    def peek(self):
        if self.top is None:
            print("Stack is Empty")
            return None
        print(self.top.data)

    def rev(self):
        temp=self.top
        while temp is not None:
            s2.push(temp.data)
            temp=temp.next
        


s1=Stack()
s2=Stack()
s1.push(10)
s1.push(20)
s1.push(30)

s1.display()
s1.rev()
s2.display()

