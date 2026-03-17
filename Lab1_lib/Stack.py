from .Node import Node
from .List import List

class Stack(List):
           
    def add_item(self, item_data=0):
        node = Node(item_data)
        new_list = {}
        new_list[0] = node
        if self.length > 0:
            new_list[0].change_link_list(self.list_of_elements[0])
            for i in range(1, self.length + 1):
                new_list[i] = self.list_of_elements[i - 1]
                if self.length > i:
                    new_list[i].change_link_list(self.list_of_elements[i])
        self.list_of_elements = new_list
        self.update_len_list()
        
    def delet_item(self):
        if self.length > 0:
            new_list = {}
            for i in range(0, self.length - 1):
                new_list[i] = self.list_of_elements[i + 1] 
            self.list_of_elements = new_list
        else:
            raise ValueError(f"Error: the stack is empty")
        self.update_len_list()
     
    def __add__(self, *other):
        
        new_stack = Stack()
        for i in other:
            if isinstance(i, Stack):
                for j in range(len(i.list_of_elements) - 1, - 1, -1):
                    new_stack.add_item(i.list_of_elements[j].data)
        
            else:
                raise ValueError(f"Error: the list contains elements that do not belong to the DStack class")
        for i in range(len(self.list_of_elements) -1 , -1, -1):
            new_stack.add_item(self.list_of_elements[i].data)
            
        return new_stack