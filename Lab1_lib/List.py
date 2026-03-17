class List():
    def __init__(self):
        self.list_of_elements = {}
        self.length = 0
        
    def update_len_list(self):
        self.length = len(self.list_of_elements)
        
    def __str__(self):
        return f'SinglyLinkedList{self.list_of_elements}'
    
    def print_list (self):
        for i in self.list_of_elements:
            print(f'{i} - {self.list_of_elements[i]}')