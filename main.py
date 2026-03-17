from Lab1_lib import Node, SinglyLinkedList, DoublyLinkedList, Stack, Queue


'''Node'''
# node1 = Node(10)
# print(node1, end='\n\n')
# node2 = Node(11)
# node3 = Node(12, [node2])
# print(f"node1 - {node1}", f"node2 - {node2}",  f"node3 - {node3}", sep='\n', end='\n\n')

# node4 = Node()
# node2.clear()
# print(f"node4 - {node4}", f"node2 - {node2}",  f"node3 - {node3}", sep='\n', end='\n\n')

'''Error Node'''
# node5 = Node("afsdag")
# n7 = int()
# node6 =  Node(15, 15)
# node6 = Node(15, [n7])

'''SinglyLinkedList'''
# s_list = SinglyLinkedList()
# s_list.add_item_top(10)
# s_list.add_item_end(11)
# print(s_list, '\n')

# s_list.add_item_top(12)
# s_list.add_item_top(13)
# s_list.add_item_end(14)
# s_list.print_list()
# print()

# s_list.add_item_after_item(15, 2)
# s_list.print_list()
# print()

# s_list.add_item_before_item(16, 3)
# s_list.print_list()
# print()

# s_list.add_item_before_item(17, 0) #тоже самое для item_number = None
# s_list.add_item_after_item(18, 7)
# s_list.print_list()
# print()

"""Error SinglyLinkedList"""
# s_list.add_item_before_item(20, 50)
# s_list.add_item_before_item(21, -3)


'''DoublyLinkedList'''
# s_list = DoublyLinkedList()
# s_list.add_item_top(10)
# s_list.add_item_end(11)
# print(s_list, '\n')

# s_list.add_item_top(12)
# s_list.add_item_top(13)
# s_list.add_item_end(14)
# s_list.print_list()
# print()

# s_list.add_item_after_item(15, 2)
# s_list.print_list()
# print()

# s_list.add_item_before_item(16, 3)
# s_list.print_list()
# print()

# s_list.add_item_before_item(17, 0) #тоже самое для item_number = None
# s_list.add_item_after_item(18, 7)
# s_list.print_list()
# print()

"""Error SinglyLinkedList"""
# s_list.add_item_before_item(20, 50)
# s_list.add_item_before_item(21, -3)

"""Stack"""

a_stack = Stack()
a_stack.add_item(10)
a_stack.add_item(11)
a_stack.add_item(12)
a_stack.add_item(13)
a_stack.add_item(14)

a_stack.delet_item()
a_stack.print_list()
print()

b_stack = Stack()
b_stack.add_item(10)
b_stack.add_item(11)
b_stack.add_item(12)
b_stack.add_item(13)
b_stack.add_item(14)

b_stack.print_list()
print()

c = a_stack + b_stack

c.print_list()
print()

a_stack.delet_item()

c.print_list()
print()

p = a_stack + b_stack + c
p.print_list()
print()
