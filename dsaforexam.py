class Node():
    def __init__(self,value):
        self.data=value
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None

    def insert(self,new_node):
        new_node=Node(new_node)
        if self.head is None:
            self.head=new_node
            return new_node
        current=self.head
        while current.next is not None:
            current=current.next
        current.next=new_node

    def insertatstart(self,new_node):
        new_node=Node(new_node)
        if self.head is None:
            self.head=new_node
            return new_node
        temp=self.head
        new_node.next=temp
        self.head=new_node
        return new_node
        
    def search(self,element):
        try:
            if self.head is None:
                raise ValueError("There is No Node")
            current=self.head
            position=0
            while current is not None:
                position+=1
                if current.data==element:
                    print("current.data",position)
                    return element
                current=current.next

            print("This elemtent is not present")
        except ValueError as e:
            print("Error",e)



    def display(self):
        current=self.head
        count=0
        while current is not None:
            print(current.data,end="->")
            count+=1
            current=current.next
        
        print(None)
        print("Length of Node",count)

    def sum(self):
        try:
            if self.head is None:
                raise ValueError("There is No Node")

            current=self.head
            total=0
            while current is not None:
                total=total+current.data
                current=current.next
            print("sum is",total)


        except ValueError as e:
            print("Error",e)

    def max(self):
        try:
            if self.head is None:
                raise ValueError("There is No Node")
            num=self.head.data    
            current=self.head.next
            while current is not None:
                if current.data>num:
                    num=current.data
                current=current.next
            print("Max num is",num)

            num=self.head.data
            current=self.head.next
            while current is not None:
                if current.data<num:
                    num=current.data
                current=current.next
            print("Min num is",num)
        
        except ValueError as e:
            print("Error",e)

    def middlenode(self):
        if self.head is None:
            print("There is no Node")
            return None
        len=0
        current=self.head
        while current is not None:
            len=len+1
            current=current.next
        if len%2==0:
            len=len/2+1
        else:
            len=len//2+1
        current=self.head
        for i in range(1,int(len)):
            current=current.next
        print(current.data)

    def insertatposition(self,new_node,pos):
        new_node=Node(new_node)
        if self.head is None:
            print("The linked list is empty your Node comes on head only")
            return None
        current=self.head
        for i in range(1,pos-1):
            current=current.next
        temp=current.next
        current.next=new_node
        new_node.next=temp

    def rev(self):
        a
        

s1=LinkedList()
s1.insert(10)
s1.insert(20)
s1.insert(100)
s1.insert(60)
s1.insert(70)
s1.insert(90)
s1.insert(55)
s1.insert(88)
s1.insert(99)
s1.insert(25)
s1.insert(48)
s1.insertatstart(0)
#s1.search(20)
#s1.sum()
s1.display()
# s1.max()
#s1.middlenode()
s1.insertatposition(101,5)
s1.display()
