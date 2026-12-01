class Node:
    def __init__(self,data):

        self.value=data
        self.right=None
        self.left=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        new_node=Node(new_node)
        if self.root is None:
            self.root=new_node
            return new_node
        current=self.root
        while True:
            if new_node.value<current.value:
                if current.left is None:
                    current.left=new_node
                    return new_node
                current=current.left
            elif new_node.value>current.value:
                if current.right is None:
                    current.right=new_node
                    return new_node
                current=current.right
            else:
                print("Duplaicate value is not accepted")
                return

    def searching(self,data):
        if self.root is None:
            print("Tree is Empty")

            



s1=BST()
s1.insert(10)   
s1.insert(20)

