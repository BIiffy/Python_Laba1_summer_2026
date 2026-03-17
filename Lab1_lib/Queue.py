from .Node import Node
from .List import List

class Queue(List):
           
    def add_item(self, item_data=0):
        node = Node(item_data)
        if self.length > 0:
            self.list_of_elements[self.length] = node
            self.list_of_elements[self.length - 1].change_link_list(node)
        else:
            self.list_of_elements[0] = node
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
        
        new_stack = Queue()
        for i in range(len(self.list_of_elements)):
            new_stack.add_item(self.list_of_elements[i].data)
        for i in other:
            if isinstance(i, Queue):
                for j in range(len(i.list_of_elements)):
                    new_stack.add_item(i.list_of_elements[j].data)
        
            else:
                raise ValueError(f"Error: the list contains elements that do not belong to the DStack class")
            
        return new_stack
