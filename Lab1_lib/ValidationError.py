class BaseValidator:
    
    def validate_type(self, data, link_list, node_class):
        if isinstance(data, int):
            if isinstance(link_list, list):
                if len(link_list) > 0:
                    for i in link_list:
                        if not isinstance(i, node_class):
                            return False, 'all link_list elements must be of type Node'
                return True, ''
            else:
                return False, 'the link_list attribute must be of type list'
        else:
            return False, 'the data attribute must be of type int'
        
class SinglyAndDoublyLinkedListValidator(BaseValidator): 
    
    def validate_type(self, data, link_list, node_class, item_number, length):
        is_valid, message = super().validate_type(data, link_list, node_class)
        if not is_valid:
            return is_valid, message
        if isinstance(item_number, int):   
            if not(length > item_number >= 0):
                return False, 'invalid value for item_number'
            else:
                return True, ''
        else:
            return False, 'invalid value for item_number'