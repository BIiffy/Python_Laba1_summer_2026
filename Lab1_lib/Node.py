from .ValidationError import BaseValidator

class Node:
    def __init__(self, data=0, link_list=None):
        self.validator = BaseValidator()
        self.data = data
        if link_list == None:
            self.link_list = [] 
        elif isinstance(link_list, list):
            self.link_list = link_list.copy()  
        else:
            self.link_list = link_list
        is_valid, message = self.validator.validate_type(self.data, self.link_list, Node)
        if not is_valid:
            raise ValueError(f"Error in the attribute data type: {message}")
            
    def clear(self):
        self.data = 0
        self.link_list = []

    def change_link_list(self, node): 
        self.link_list = [node]
    
    def __repr__(self):
        s = [str(i.data) for i in self.link_list]
        s = ', '.join(s)
        if len(s) > 0:
            return f"Node(data = {self.data}, link_list = {s})"   
        else:
            return  f"Node(data = {self.data}, link_list = )" 