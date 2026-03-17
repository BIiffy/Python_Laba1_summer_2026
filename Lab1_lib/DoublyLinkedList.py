from .Node import Node
from .List import List
from .ValidationError import SinglyAndDoublyLinkedListValidator

class DoublyLinkedList(List):
        
    def add_item_end(self, item_data=0):
        node = Node(item_data)
        if self.length > 0:
            last_node = self.list_of_elements[self.length - 1]
            self.list_of_elements[self.length - 1].link_list = last_node.link_list + [node]
            node.change_link_list(last_node)
            self.list_of_elements[self.length - 1] = last_node 
        self.list_of_elements[self.length] = node 
        self.update_len_list()
           
    def add_item_top(self, item_data=0):
        node = Node(item_data)
        if self.length > 0:
            new_list_of_elements = {}
            next_node = self.list_of_elements[0]
            self.list_of_elements[0].link_list = [node] + next_node.link_list
            node.change_link_list(next_node)
            new_list_of_elements[0] = node
            self.update_len_list()
            for i in range(1, self.length + 1):
                new_list_of_elements[i] = self.list_of_elements[i - 1]  
            self.list_of_elements = new_list_of_elements   
        else:
            self.list_of_elements[self.length] = node 
        self.update_len_list()
        
    def add_item_before_item(self, item_data=0, item_number=None):
        if item_number == 0 or item_number == None:
            self.add_item_top(item_data)
        else:
            node = Node(item_data)
            self.validator = SinglyAndDoublyLinkedListValidator()
            is_valid, message = self.validator.validate_type(node.data, node.link_list, Node, item_number, self.length)
            if not is_valid:
                raise ValueError(f"Error when assigning attributes: {message}")
            next_node = self.list_of_elements[item_number]
            last_node = self.list_of_elements[item_number - 1]
            node.link_list = [last_node] + [next_node]
            self.list_of_elements[item_number - 1].link_list = [self.list_of_elements[item_number - 1].link_list[0]] + [node]
            self.list_of_elements[item_number].link_list = [node] + [self.list_of_elements[item_number].link_list[1]] 
            
            new_list_of_elements = {}
            for i in range(item_number):
                new_list_of_elements[i] = self.list_of_elements[i]
        
            new_list_of_elements[item_number] = node

            for i in range(item_number, self.length):
                new_list_of_elements[i + 1] = self.list_of_elements[i]
        
            self.list_of_elements = new_list_of_elements
            self.update_len_list()
            
    def add_item_after_item(self, item_data=0, item_number=None):
        if item_number == self.length - 1 or item_number == None:
            self.add_item_end(item_data)
        else:
            node = Node(item_data)
            self.validator = SinglyAndDoublyLinkedListValidator()
            is_valid, message = self.validator.validate_type(node.data, node.link_list, Node, item_number, self.length)
            if not is_valid:
                raise ValueError(f"Error when assigning attributes: {message}")
            item_number = item_number + 1
            next_node = self.list_of_elements[item_number]
            last_node = self.list_of_elements[item_number - 1]
            node.link_list = [last_node] + [next_node]
            self.list_of_elements[item_number - 1].link_list = [self.list_of_elements[item_number - 1].link_list[0]] + [node]
            self.list_of_elements[item_number].link_list = [node] + [self.list_of_elements[item_number].link_list[1]] 
            
            new_list_of_elements = {}
            for i in range(item_number):
                new_list_of_elements[i] = self.list_of_elements[i]
        
            new_list_of_elements[item_number] = node

            for i in range(item_number, self.length):
                new_list_of_elements[i + 1] = self.list_of_elements[i]
        
            self.list_of_elements = new_list_of_elements
            self.update_len_list()